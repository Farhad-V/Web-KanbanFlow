const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const ts = require('typescript');
const { renderToStaticMarkup } = require('react-dom/server');

// Render the actual component with controlled analytics-query outcomes.
function renderAnalytics(query, workspaceId = 42) {
    const source = fs.readFileSync(path.join(__dirname, '../src/features/workspaces/components/WorkspaceAnalyticsDashboard.tsx'), 'utf8');
    const compiled = ts.transpileModule(source, { compilerOptions: {
        module: ts.ModuleKind.CommonJS, jsx: ts.JsxEmit.ReactJSX,
    } }).outputText;
    const exports = {};
    let queryOptions;
    let request;
    vm.runInNewContext(compiled, { exports, require(name) {
        if (name === '@tanstack/react-query') return {
            useQuery: (options) => { queryOptions = options; return query; },
        };
        if (name === '../api') return {
            getWorkspaceAnalytics: (...args) => { request = args; },
        };
        return require(name);
    } });
    const html = renderToStaticMarkup(exports.default({ workspaceId }));
    queryOptions.queryFn();
    return { html, options: queryOptions, request };
}

const analytics = {
    summary: { members: 8, projects: 3, boards: 5, tasks: 17, open_tasks: 12, completed_tasks: 5, overdue_tasks: 2, due_today_tasks: 1 },
    projects_by_status: { active: 1, completed: 1, archived: 1 },
    tasks_by_status: { open: 12, completed: 5, overdue: 2, due_today: 1 },
    tasks_by_priority: { low: 2, medium: 6, high: 8, urgent: 1 },
    upcoming_tasks: [],
    assigned_to_me: [],
};

test('analytics preserves query scope, request limits and loading/error states', () => {
    const loading = renderAnalytics({ isPending: true });
    assert.match(loading.html, /Loading workspace analytics/);
    assert.doesNotMatch(loading.html, /Workspace overview/);
    assert.equal(JSON.stringify(loading.options.queryKey), '["workspace-analytics",42]');
    assert.equal(JSON.stringify(loading.request), '[42,{"upcoming_limit":10,"assigned_limit":10}]');
    assert.equal(loading.options.retry, false);
    assert.equal(loading.options.enabled, true);
    assert.equal(renderAnalytics({ isPending: true }, 1.5).options.enabled, false);
    const error = renderAnalytics({ isError: true });
    assert.match(error.html, /Unable to load workspace analytics/);
    assert.doesNotMatch(error.html, /Workspace overview/);
});

test('analytics renders summary, distribution order, emphasized metrics and empty states', () => {
    const { html } = renderAnalytics({ data: analytics });
    const headings = [...html.matchAll(/<h3[^>]*>([^<]+)<\/h3>/g)].map((match) => match[1]);
    assert.deepEqual(headings, ['Projects by status', 'Tasks by status', 'Tasks by priority', 'Upcoming tasks', 'Assigned to me']);
    assert.equal((html.match(/<article class="summary-card/g) || []).length, 8);
    assert.match(html, /Members<\/p><p[^>]*>8<\/p>/);
    assert.match(html, /Open tasks<\/p><p[^>]*>12<\/p>/);
    assert.match(html, /Overdue<\/dt><dd class="font-semibold text-red-400">2<\/dd>/);
    assert.match(html, /Due today<\/dt><dd class="font-semibold text-amber-300">1<\/dd>/);
    assert.match(html, /Urgent<\/dt><dd class="font-semibold text-red-400">1<\/dd>/);
    assert.match(html, /No upcoming tasks were found/);
    assert.match(html, /No open tasks are assigned to you/);
});

test('analytics renders both task lists with task context and optional fields', () => {
    const { html } = renderAnalytics({ data: {
        ...analytics,
        upcoming_tasks: [{
            id: 1, title: 'Release notes', priority: 'high', due_date: 'not-a-date',
            assignee: { name: 'Demo Teammate' },
            column: { name: 'Review', board: { name: 'Delivery', project: { name: 'Demo' } } },
        }],
        assigned_to_me: [{ id: 2, title: 'Review plan', priority: 'low', due_date: null }],
    } });
    assert.match(html, /Release notes/);
    assert.match(html, /Demo \/ Delivery \/ Review/);
    assert.match(html, /Due: not-a-date/);
    assert.match(html, /Assigned to: Demo Teammate/);
    assert.match(html, /Review plan/);
    assert.match(html, /Due: No due date/);
    assert.doesNotMatch(html, /No upcoming tasks were found|No open tasks are assigned to you/);
});
