# KanbanFlow core user journeys

[Project overview](../../../../../README.md) · [Local setup](../../../07-Deployment-Release/Reference/local-setup.md) · [Browser acceptance procedure](../../../06-Testing/Reference/browser-acceptance.md)

Use an isolated demonstration installation for this walkthrough. The names below are
examples, not existing accounts. Register with your own unique email and password;
do not include actual credentials in screenshots or evidence. The application requires
a running API, frontend, and application database.

## A first board, from sign-in to movement

1. Open the frontend URL from the local setup. Choose **Register**, enter Name,
   Email, Password, and Confirm password, and select **Create account**. If the
   fields are invalid, correct them before submitting again. Existing users choose
   **Sign in** instead. The **Show password** control temporarily reveals text.
2. On Dashboard, select **Create workspace**. Enter a recognizable name and
   select visibility, then submit. Open its card to see Workspace projects.
   An empty Dashboard means no workspace is currently available to the account.
3. Enter a Project name and optional dates/description, leave status Active for
   this walkthrough, and select **Create project**. Open the project card.
4. Enter a Board name, choose **Workspace** visibility and select **Create board**.
   Open the board. A second board with **Private** visibility is useful when
   testing role-specific access; do not assume private means owner-only (see below).
5. Select **Add column** and create two columns, e.g. Backlog with no WIP limit
   and Ready with WIP limit 1. Close the column form when finished. On a column,
   select **Add task**, enter a title, optionally set priority, assignee, due date,
   and description, and select **Create task**. A task represents recorded work,
   not a message to another service.
6. In a board, switch between **Detailed** and **Overview** with the segmented
   controls. Use the drag handle on a task to move or reorder it. For keyboard
   operation, focus a Drag task handle, press Space to pick up, use an arrow key
   toward another task, and press Space to drop; Escape cancels a drag. Confirm the
   intended order and refresh to check that it persisted. The automated keyboard
   example covers a downward reorder within a column, not every possible key path.
7. For WIP testing, put an active task into Ready, then attempt to create or move
   another active task there. The second active task should be rejected with a WIP
   limit message, and movement feedback should return to persisted state. Select
   **Complete** on the first task to free capacity. A subsequent move can succeed;
   verify with a refresh. **Reopen** is a new active-task operation and can likewise
   be refused if capacity has been filled in the meantime.

## Members, authority and notifications

Open the workspace as its owner. In **Workspace members**, provide the email
of another registered user, select Member, Manager, or Viewer, and choose
**Add member**. The second user must have a separate account. An owner may change
the role or select **Remove**. A manager can manage projects/boards, but only the
owner can add, remove, or change workspace members. Member and Viewer roles
do not have board-management controls enabled.

A workspace-visible board can be read by workspace members. Private boards are
visible to authorized owner/manager/creator members; an ordinary member cannot
see an owner-created private board just by knowing its URL. The server checks
authority even if a stale browser view or direct URL still points to a former
workspace. Revisit as each actor before assuming access was removed.

When creating (or editing) a task, select a current workspace member from the
Assignee field. In the assignee's Dashboard, open **Notifications** to inspect
the assignment message; use **Mark as read** to clear its unread state. Notification
read state belongs to that account. No external email or notification delivery is
implied.

## Navigation and feedback

Use the breadcrumbs or page back links to return from a board to its project,
workspace, and Dashboard. The Color theme select offers **Light**, **Dark**, and
**System**. Theme preference persists in the browser, and System follows its
color-scheme preference. With a reduced-motion system preference, page transition
and standard control animations are disabled. Narrow boards intentionally scroll
horizontally within the board; use Overview or horizontal scrolling to reach
columns, not the browser's page-level horizontal scrollbar.

Keyboard users can use the Skip to content link, Tab to controls, and Enter/Space
to activate buttons. The workspace creation dialog focuses the Name field and
provides Escape to close when not busy. For a rejected or slow operation, read
its status/error and check the authoritative state before retrying. If checking
the authenticated session fails because the API cannot be reached, select
**Try again** after service recovery. A genuine expired/logged-out session
instead returns to Sign in. Use **Sign out** on Dashboard before leaving a
shared browser.

## Evidence and limits

The linked browser acceptance procedure runs real registration, workspace
membership, project/board/column/task creation, WIP and keyboard/pointer movement,
role restriction, notification, theme, viewport and session scenarios in an
isolated MySQL-backed application. Refer to its exact candidate CI result and
retained test report; this document alone is **not** a passing test result.
Unexecuted keyboard routes, screen-reader/contrast/zoom evaluation, complete
browser compatibility and concurrent MySQL operation schedules require separate
evidence. Report observed difficulties against a SHA; do not apply this guide as
a production deployment or account recovery procedure.
