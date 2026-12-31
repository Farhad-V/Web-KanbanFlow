const {test, expect} = require('@playwright/test');
const {randomUUID} = require('node:crypto');

const SPA = 'http://127.0.0.1:5173';
const API = 'http://127.0.0.1:8000';
const password = 'Disposable-browser-QA-only-123!';
const columnCard = (page, name) => page.locator('.kanban-column').filter({
  has: page.getByRole('heading', {name, exact: true}),
});
const taskCard = (page, title) => page.locator('.draggable-task').filter({
  has: page.getByRole('heading', {name: title, exact: true}),
});
const taskTitles = (column) => column.locator('h4');
const linkTo = (page, heading) => page.getByRole('link').filter({
  has: page.getByRole('heading', {name: heading, exact: true}),
});
const mutation = (page, suffix, method = 'POST') => page.waitForResponse(
  response => new URL(response.url()).pathname.endsWith(suffix)
    && response.request().method() === method
);
async function submit(page, suffix, button, status = 201, method = 'POST') {
  const response = mutation(page, suffix, method);
  await button.click();
  const result = await response;
  expect(result.status()).toBe(status);
  return result.json();
}
async function browserApi(page, path, method = 'GET', body) {
  // Requests originate from the actual SPA with its session/CSRF cookies.
  return page.evaluate(async ({api, path, method, body}) => {
    const headers = {Accept: 'application/json'};
    const xsrf = document.cookie.split('; ').find(part => part.startsWith('XSRF-TOKEN='));
    if (xsrf) headers['X-XSRF-TOKEN'] = decodeURIComponent(xsrf.slice('XSRF-TOKEN='.length));
    if (body !== undefined) headers['Content-Type'] = 'application/json';
    const response = await fetch(api + path, {method, headers, credentials: 'include',
      body: body === undefined ? undefined : JSON.stringify(body)});
    return {status: response.status, json: await response.json()};
  }, {api: API, path, method, body});
}
async function register(page, name, email) {
  await page.goto(SPA + '/register');
  await page.getByLabel('Name', {exact: true}).fill(name);
  await page.getByLabel('Email', {exact: true}).fill(email);
  await page.getByLabel('Password', {exact: true}).fill(password);
  await page.getByLabel('Confirm password', {exact: true}).fill(password);
  const response = await submit(page, '/register', page.getByRole('button', {name: 'Create account'}));
  await expect(page).toHaveURL(SPA + '/dashboard');
  await expect(page.getByRole('heading', {name: 'Dashboard', exact: true})).toBeVisible();
  expect((await browserApi(page, '/api/user')).json.id).toBe(response.user.id);
  return response.user.id;
}
async function addColumn(page, name, limit = '') {
  if (!(await page.getByLabel('Column name', {exact: true}).isVisible())) {
    await page.getByRole('button', {name: 'Add column', exact: true}).click();
  }
  await page.getByLabel('Column name', {exact: true}).fill(name);
  // This label also contains the explanatory text.
  await page.getByLabel(/WIP limit/).fill(limit);
  const response = await submit(page, '/columns', page.getByRole('button', {name: 'Create column'}));
  await expect(columnCard(page, name)).toBeVisible();
  return response.data.id;
}
async function addTask(page, column, title, {assignee, status = 201} = {}) {
  const card = columnCard(page, column);
  if (!(await card.getByLabel('Task title', {exact: true}).isVisible())) {
    await card.getByRole('button', {name: 'Add task', exact: true}).click();
  }
  await card.getByLabel('Task title', {exact: true}).fill(title);
  if (assignee !== undefined) {
    await expect(card.getByLabel(/Assignee/)).toBeEnabled();
    await card.getByLabel(/Assignee/).selectOption(String(assignee));
  }
  return submit(page, '/tasks', card.getByRole('button', {name: 'Create task', exact: true}), status);
}
async function pointerMove(page, source, target) {
  const handle = source.getByRole('button', {name: 'Drag task', exact: true});
  await target.scrollIntoViewIfNeeded();
  await handle.scrollIntoViewIfNeeded();
  const start = await handle.boundingBox();
  const end = await target.boundingBox();
  expect(start).not.toBeNull();
  expect(end).not.toBeNull();
  await page.mouse.move(start.x + start.width / 2, start.y + start.height / 2);
  await page.mouse.down();
  await page.mouse.move(start.x + start.width / 2 + 12, start.y + start.height / 2, {steps: 3});
  await page.mouse.move(end.x + end.width / 2, end.y + end.height / 2, {steps: 20});
  await page.mouse.up();
}
async function noDocumentOverflow(page) {
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1)).toBe(true);
}

test('real MySQL-backed protected journey, roles, WIP rollback, keyboard and themes', async ({page: owner, browser}, testInfo) => {
  const unique = randomUUID().slice(0, 8);
  const ownerEmail = 'qa-owner-' + unique + '@example.test';
  const memberEmail = 'qa-member-' + unique + '@example.test';
  const workspaceName = 'QA workspace ' + unique;
  const projectName = 'QA delivery ' + unique;
  const boardName = 'QA shared board ' + unique;
  const privateName = 'QA private board ' + unique;
  const memberContext = await browser.newContext({viewport: {width: 1440, height: 1100}, reducedMotion: 'reduce'});
  const member = await memberContext.newPage();
  let workspaceId, projectId, boardId, privateId, backlogId, readyId, alphaId, memberId;
  const workspaceURL = () => `/workspaces/${workspaceId}`;
  const projectURL = () => `${workspaceURL()}/projects/${projectId}`;
  const boardURL = () => `${projectURL()}/boards/${boardId}`;
  const boardApi = () => '/api' + boardURL();

  try {
    await test.step('guest redirect, validation, password visibility and real registration', async () => {
      await owner.goto(SPA + '/dashboard');
      await expect(owner).toHaveURL(SPA + '/login');
      expect((await browserApi(owner, '/api/user')).status).toBe(401);
      await owner.getByRole('button', {name: 'Sign in', exact: true}).click();
      await expect(owner.getByRole('alert').filter({hasText: 'Enter a valid email address.'})).toBeVisible();
      await owner.getByRole('button', {name: 'Show password'}).click();
      await expect(owner.getByLabel('Password', {exact: true})).toHaveAttribute('type', 'text');
      await owner.getByRole('button', {name: 'Hide password'}).click();
      await expect(owner.getByLabel('Password', {exact: true})).toHaveAttribute('type', 'password');
      await register(owner, 'QA owner', ownerEmail);
      await expect(owner.getByRole('heading', {name: 'No workspaces yet'})).toBeVisible();
      memberId = await register(member, 'QA member', memberEmail);
    });

    await test.step('create workspace by keyboard, modal focus and real membership mutation', async () => {
      const open = owner.getByRole('button', {name: 'Create workspace', exact: true});
      await open.focus();
      await expect(open).toBeFocused();
      await owner.keyboard.press('Enter');
      const dialog = owner.getByRole('dialog', {name: 'Create workspace'});
      await expect(dialog.getByLabel('Name', {exact: true})).toBeFocused();
      await owner.keyboard.press('Escape');
      await expect(dialog).toHaveCount(0);
      await expect(open).toBeFocused();
      await open.click();
      await dialog.getByLabel('Name', {exact: true}).fill(workspaceName);
      await dialog.getByLabel('Visibility', {exact: true}).selectOption('private');
      const response = await submit(owner, '/workspaces', dialog.getByRole('button', {name: 'Create workspace'}));
      workspaceId = response.data.id;
      await linkTo(owner, workspaceName).click();
      await expect(owner).toHaveURL(SPA + workspaceURL());
      await expect(owner.getByRole('heading', {name: workspaceName, exact: true})).toBeVisible();
      await owner.getByLabel('Member email').fill(memberEmail);
      await owner.getByLabel('New member role').selectOption('member');
      await submit(owner, '/members', owner.getByRole('button', {name: 'Add member'}));
      await expect(owner.getByText(memberEmail, {exact: true})).toBeVisible();
      const result = await browserApi(owner, '/api' + workspaceURL());
      expect(result.json.data.members.find(item => item.id === memberId).pivot.role).toBe('member');
    });

    await test.step('create project, public-within-workspace and private boards, and columns through UI', async () => {
      await owner.getByLabel('Project name').fill(projectName);
      const project = await submit(owner, '/projects', owner.getByRole('button', {name: 'Create project'}));
      projectId = project.data.id;
      await linkTo(owner, projectName).click();
      await expect(owner).toHaveURL(SPA + projectURL());
      await owner.getByLabel('Board name').fill(boardName);
      await owner.getByLabel(/^Visibility/).selectOption('workspace');
      const board = await submit(owner, '/boards', owner.getByRole('button', {name: 'Create board'}));
      boardId = board.data.id;
      await owner.getByLabel('Board name').fill(privateName);
      await owner.getByLabel(/^Visibility/).selectOption('private');
      const hidden = await submit(owner, '/boards', owner.getByRole('button', {name: 'Create board'}));
      privateId = hidden.data.id;
      await expect(linkTo(owner, privateName)).toBeVisible();
      await linkTo(owner, boardName).click();
      await expect(owner).toHaveURL(SPA + boardURL());
      await expect(owner.getByText('No columns have been created on this board.')).toBeVisible();
      backlogId = await addColumn(owner, 'QA Backlog');
      readyId = await addColumn(owner, 'QA Ready', '1');
      await owner.getByRole('button', {name: 'Close form', exact: true}).click();
      await expect(columnCard(owner, 'QA Ready').getByText('WIP 1', {exact: true})).toBeVisible();
      expect((await browserApi(owner, boardApi() + '/columns')).json.data.map(value => value.id)).toEqual([backlogId, readyId]);
    });

    await test.step('task assignment, real WIP creation rejection and keyboard ordering', async () => {
      const alpha = await addTask(owner, 'QA Backlog', 'QA Alpha', {assignee: memberId});
      alphaId = alpha.data.id;
      await expect(taskCard(owner, 'QA Alpha').getByText('QA member', {exact: true})).toBeVisible();
      const beta = await addTask(owner, 'QA Backlog', 'QA Beta');
      await addTask(owner, 'QA Ready', 'QA Blocker');
      await addTask(owner, 'QA Ready', 'QA overflow', {status: 422});
      await expect(columnCard(owner, 'QA Ready').getByRole('alert').filter({hasText: 'WIP limit'})).toBeVisible();
      await expect(taskCard(owner, 'QA overflow')).toHaveCount(0);
      await columnCard(owner, 'QA Ready').getByRole('button', {name: 'Close task form'}).click();
      await owner.getByRole('button', {name: 'Overview', exact: true}).click();
      const backlog = columnCard(owner, 'QA Backlog');
      await expect(taskTitles(backlog)).toHaveText(['QA Alpha', 'QA Beta']);
      const handle = taskCard(owner, 'QA Alpha').getByRole('button', {name: 'Drag task'});
      await handle.focus();
      await expect(handle).toBeFocused();
      await owner.keyboard.press('Space');
      // Dnd-kit's keyboard sensor attaches asynchronously after activation.
      // Wait until its real drag state and a browser frame are ready.
      await expect(handle).toHaveAttribute('aria-pressed', 'true');
      await owner.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
      await owner.keyboard.press('ArrowDown');
      await expect(owner.getByRole('status').filter({hasText: 'droppable area task-' + beta.data.id})).toHaveCount(1);
      const response = mutation(owner, '/move', 'PATCH');
      await owner.keyboard.press('Space');
      expect((await response).status()).toBe(200);
      await expect(taskTitles(backlog)).toHaveText(['QA Beta', 'QA Alpha']);
      await owner.reload();
      await expect(taskTitles(backlog)).toHaveText(['QA Beta', 'QA Alpha']);
      await expect(owner.getByRole('button', {name: 'Overview', exact: true})).toHaveAttribute('aria-pressed', 'true');
    });

    await test.step('optimistic movement visibly rolls back after real MySQL-backed WIP rejection; capacity then permits move', async () => {
      // Delay only the actual outbound move, so the optimistic UI can be observed.
      // Continue it unchanged to Laravel and let the database-backed limit reject it.
      const movePattern = '**/tasks/*/move';
      let release;
      const gate = new Promise(resolve => { release = resolve; });
      const handler = async route => {
        if (route.request().method() === 'PATCH') await gate;
        await route.continue();
      };
      await owner.route(movePattern, handler);
      const rejected = mutation(owner, '/move', 'PATCH');
      try {
        await pointerMove(owner, taskCard(owner, 'QA Alpha'), taskCard(owner, 'QA Blocker'));
        await expect(columnCard(owner, 'QA Ready').getByRole('heading', {name: 'QA Alpha'})).toBeVisible();
        await expect(owner.getByRole('status').filter({hasText: 'Moving task...'})).toBeVisible();
      } finally {
        release();
      }
      const result = await rejected;
      expect(result.status()).toBe(422);
      await owner.unroute(movePattern, handler);
      await expect(owner.getByRole('alert').filter({hasText: 'WIP limit'})).toBeVisible();
      await expect(taskTitles(columnCard(owner, 'QA Backlog'))).toHaveText(['QA Beta', 'QA Alpha']);
      await expect(taskTitles(columnCard(owner, 'QA Ready'))).toHaveText(['QA Blocker']);
      await owner.reload();
      await expect(taskTitles(columnCard(owner, 'QA Backlog'))).toHaveText(['QA Beta', 'QA Alpha']);
      await expect(taskTitles(columnCard(owner, 'QA Ready'))).toHaveText(['QA Blocker']);

      const complete = mutation(owner, '/tasks/' + (await browserApi(owner, boardApi() + '/columns/' + readyId + '/tasks')).json.data[0].id, 'PATCH');
      await taskCard(owner, 'QA Blocker').getByRole('button', {name: 'Complete'}).click();
      expect((await complete).status()).toBe(200);
      await expect(taskCard(owner, 'QA Blocker').getByRole('button', {name: 'Reopen'})).toBeVisible();
      const accepted = mutation(owner, '/move', 'PATCH');
      await pointerMove(owner, taskCard(owner, 'QA Alpha'), taskCard(owner, 'QA Blocker'));
      expect((await accepted).status()).toBe(200);
      await owner.reload();
      await expect(taskTitles(columnCard(owner, 'QA Backlog'))).toHaveText(['QA Beta']);
      await expect(columnCard(owner, 'QA Ready').getByRole('heading', {name: 'QA Alpha'})).toBeVisible();
      const ready = (await browserApi(owner, boardApi() + '/columns/' + readyId + '/tasks')).json.data;
      expect(ready.find(item => item.id === alphaId).assigned_to).toBe(memberId);
      expect(ready.filter(item => item.completed_at === null).map(item => item.id)).toEqual([alphaId]);
    });

    await test.step('member restrictions, isolated notifications, manager role and removed membership', async () => {
      await member.goto(SPA + projectURL());
      await expect(linkTo(member, boardName)).toBeVisible();
      await expect(linkTo(member, privateName)).toHaveCount(0);
      const privateResponse = await browserApi(member, '/api' + projectURL() + '/boards/' + privateId);
      expect(privateResponse.status).toBe(403);
      await member.goto(SPA + projectURL() + '/boards/' + privateId);
      await expect(member.getByText('Unable to load the board.')).toBeVisible();
      await member.goto(SPA + boardURL());
      await expect(taskCard(member, 'QA Alpha')).toBeVisible();
      await expect(columnCard(member, 'QA Ready').getByRole('button', {name: 'Add task'})).toBeDisabled();
      await expect(taskCard(member, 'QA Alpha').getByRole('button', {name: 'Drag task'})).toBeDisabled();
      expect((await browserApi(member, boardApi() + '/columns/' + readyId + '/tasks/' + alphaId + '/move',
        'PATCH', {column_id: backlogId, position: 1})).status).toBe(403);

      await member.goto(SPA + '/dashboard');
      await member.getByRole('button', {name: /Notifications/}).click();
      const panel = member.getByRole('region', {name: 'Notifications'});
      await expect(panel.getByText('QA owner assigned you to task "QA Alpha".', {exact: true})).toBeVisible();
      await panel.getByRole('button', {name: 'Mark as read', exact: true}).click();
      await expect(panel.getByText('0 unread', {exact: true})).toBeVisible();

      await owner.goto(SPA + workspaceURL());
      const memberRow = owner.getByText(memberEmail, {exact: true}).locator('../..');
      await expect(memberRow.getByRole('combobox')).toHaveValue('member');
      const addedRole = mutation(owner, '/members/' + memberId, 'PATCH');
      await memberRow.getByRole('combobox').selectOption('manager');
      expect((await addedRole).status()).toBe(200);
      await expect(memberRow.getByRole('combobox')).toHaveValue('manager');
      await member.goto(SPA + projectURL());
      await expect(linkTo(member, privateName)).toBeVisible();
      await member.goto(SPA + workspaceURL());
      await expect(member.getByRole('button', {name: 'Create project'})).toBeVisible();
      await member.getByLabel('Member email').fill('qa-unregistered@example.test');
      await expect(member.getByRole('button', {name: 'Add member'})).toBeDisabled();
      expect((await browserApi(member, '/api' + workspaceURL() + '/members/' + memberId,
        'PATCH', {role: 'viewer'})).status).toBe(403);

      const removed = mutation(owner, '/members/' + memberId, 'DELETE');
      await memberRow.getByRole('button', {name: 'Remove', exact: true}).click();
      expect((await removed).status()).toBe(200);
      await expect(owner.getByText(memberEmail, {exact: true})).toHaveCount(0);
      await member.reload();
      await expect(member.getByText('Unable to load the workspace.')).toBeVisible();
      expect((await browserApi(member, '/api' + workspaceURL())).status).toBe(403);
    });

    await test.step('responsive board, theme persistence/system, focus and reduced motion', async () => {
      await owner.goto(SPA + boardURL());
      await expect(taskCard(owner, 'QA Alpha')).toBeVisible();
      const theme = owner.getByLabel('Color theme');
      await theme.selectOption('dark');
      await expect(owner.locator('html')).toHaveAttribute('data-theme', 'dark');
      await owner.reload();
      await expect(theme).toHaveValue('dark');
      await expect(owner.locator('html')).toHaveAttribute('data-theme', 'dark');
      await theme.selectOption('light');
      await expect(owner.locator('html')).toHaveAttribute('data-theme', 'light');
      await owner.emulateMedia({colorScheme: 'dark', reducedMotion: 'reduce'});
      await theme.selectOption('system');
      await expect(owner.locator('html')).toHaveAttribute('data-theme', 'dark');
      await owner.emulateMedia({colorScheme: 'light', reducedMotion: 'reduce'});
      await expect(owner.locator('html')).toHaveAttribute('data-theme', 'light');
      // Theme control belongs to the shell and can resolve before the reloaded
      // protected board. Measure only after the actual board controls mount.
      const overview = owner.getByRole('button', {name: 'Overview', exact: true});
      await expect(overview).toBeVisible();
      await expect(taskCard(owner, 'QA Alpha')).toBeVisible();
      expect(await owner.locator('.page-frame').evaluate(element => getComputedStyle(element).animationName)).toBe('none');
      expect(await overview.evaluate(element => getComputedStyle(element).transitionProperty)).toBe('none');
      await noDocumentOverflow(owner);
      await testInfo.attach('desktop-overview', {body: await owner.screenshot(), contentType: 'image/png'});
      await owner.setViewportSize({width: 390, height: 844});
      await owner.getByRole('button', {name: 'Detailed', exact: true}).click();
      await expect(owner.getByRole('button', {name: 'Add column'})).toBeVisible();
      await noDocumentOverflow(owner);
      const track = owner.locator('.kanban-track');
      expect(await track.evaluate(element => element.scrollWidth > element.clientWidth)).toBe(true);
      await taskCard(owner, 'QA Alpha').scrollIntoViewIfNeeded();
      await expect(taskCard(owner, 'QA Alpha').getByRole('button', {name: 'Edit', exact: true})).toBeInViewport();
      await testInfo.attach('narrow-detailed', {body: await owner.screenshot(), contentType: 'image/png'});
    });

    await test.step('session loading, unavailable API feedback/retry, logout and real sign-in', async () => {
      await owner.setViewportSize({width: 1440, height: 1100});
      let release;
      const gate = new Promise(resolve => { release = resolve; });
      let sessionMode = 'delay';
      // Keep exactly one handler installed. Changing its mode after the observed
      // state avoids unroute racing a pending continuation of a real request.
      await owner.route('**/api/user', async route => {
        const mode = sessionMode;
        if (mode === 'delay') await gate;
        if (mode === 'unavailable') await route.abort('failed');
        else await route.continue();
      });
      try {
        await owner.goto(SPA + '/dashboard');
        await expect(owner.getByRole('status').filter({hasText: 'Loading session'})).toBeVisible();
      } finally {
        sessionMode = 'live';
        release();
      }
      await expect(owner.getByRole('heading', {name: 'Dashboard', exact: true})).toBeVisible();

      sessionMode = 'unavailable';
      await owner.reload();
      await expect(owner.getByRole('alert').getByRole('heading', {name: 'Unable to check your session'})).toBeVisible();
      await testInfo.attach('session-retry', {body: await owner.screenshot(), contentType: 'image/png'});
      sessionMode = 'live';
      await owner.getByRole('button', {name: 'Try again', exact: true}).click();
      await expect(owner.getByRole('heading', {name: 'Dashboard', exact: true})).toBeVisible();

      await submit(owner, '/logout', owner.getByRole('button', {name: 'Sign out'}), 200);
      await expect(owner).toHaveURL(SPA + '/login');
      expect((await browserApi(owner, '/api/user')).status).toBe(401);
      await owner.goto(SPA + boardURL());
      await expect(owner).toHaveURL(SPA + '/login');
      await owner.getByLabel('Email', {exact: true}).fill(ownerEmail);
      await owner.getByLabel('Password', {exact: true}).fill(password);
      await submit(owner, '/login', owner.getByRole('button', {name: 'Sign in', exact: true}), 200);
      await expect(owner).toHaveURL(SPA + '/dashboard');
      await owner.goto(SPA + boardURL());
      await expect(taskCard(owner, 'QA Alpha')).toBeVisible();
    });
  } finally {
    await memberContext.close();
  }
});
