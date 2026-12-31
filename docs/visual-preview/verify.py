"""Offline Playwright verification of the synthetic demo; not application E2E."""
from pathlib import Path
import argparse
import os
from playwright.sync_api import sync_playwright, expect

parser = argparse.ArgumentParser()
parser.add_argument("--screenshots", action="store_true")
parser.add_argument("--url", help="Optional HTTP entry point for the same static files")
args = parser.parse_args()
root = Path(__file__).resolve().parent
url = (args.url or (root / "index.html").as_uri()).rstrip("#")
screens = root / "screenshots"
def screenshot(name):
    if args.screenshots:
        page.wait_for_timeout(4700)
        page.screenshot(path=str(screens / (name+".jpg")), type="jpeg", quality=86, full_page=True)
def go(route):
    page.evaluate("(hash) => location.hash=hash", route)
    page.wait_for_function("(hash)=>location.hash==='#'+hash",arg=route)
def heading(value):
    expect(page.get_by_role("heading",name=value,exact=True).first).to_be_visible()
def login(uid=1):
    page.locator('[data-account="%s"]'%uid).click()
    page.locator("#auth-form button[type=submit]").click()
    heading("Dashboard")
def click_menu(id):
    page.locator('[data-resource="%s"]'%id).first.click()
    expect(page.locator("#resource-dialog")).to_be_visible()
def save_resource(**fields):
    for name,val in fields.items():
        field=page.locator('#resource-form [name="%s"]'%name)
        if field.evaluate("e=> e.tagName")== "SELECT":
            field.select_option(str(val))
        else:
            field.fill(str(val))
    page.locator("#resource-save").click()
    expect(page.locator("#resource-dialog")).not_to_be_visible()
def logout():
    page.locator("[data-logout]").click()
    heading("Sign in")
def delete(spec):
    page.locator('[data-delete="%s"]'%spec).first.click()
    page.locator("#resource-save").click()
    expect(page.locator("#resource-dialog")).not_to_be_visible()
def open_board_21():
    go("board/21")
    heading("Delivery board")

with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None, args=["--no-sandbox","--disable-dev-shm-usage"])
    page=browser.new_page(viewport={"width":1440,"height":1000},device_scale_factor=1,reduced_motion="reduce")
    errors=[];external=[];failed=[]
    page.on("pageerror",lambda e: errors.append(str(e)))
    origin=url.partition("/index.html")[0] if url.startswith(("http://","https://")) else None
    page.on("request",lambda r: external.append(r.url) if r.url.startswith(("http://","https://")) and not (origin and r.url.startswith(origin+"/")) else None)
    page.on("requestfailed",lambda r: failed.append((r.url,r.failure)))
    page.goto(url)
    heading("Sign in")
    screenshot("login")
    assert page.locator(".demo-account").count()==4
    assert len(set(page.locator(".demo-account .face").evaluate_all("els=>els.map(e=>getComputedStyle(e).backgroundPosition)")))==4
    page.locator("#demo-password").fill("invalid")
    page.locator("#auth-form button[type=submit]").click()
    expect(page.locator("#auth-error")).to_be_visible()
    page.locator("[data-password-toggle]").click()
    assert page.locator("#demo-password").get_attribute("type")=="text"
    login()
    screenshot("dashboard")
    page.locator("#workspace-cards-search").fill("nothing matches")
    expect(page.locator("#workspace-cards-empty")).to_be_visible()
    page.locator("#workspace-cards-search").fill("")
    page.get_by_role("link",name="Open workspace →").click()
    heading("Studio team")
    expect(page.locator("#content").get_by_text("Farhad Valizadegan",exact=True)).to_be_visible()
    screenshot("workspace")
    # Owner membership role changes.
    click_menu("members:4:1"); save_resource(role="member")
    click_menu("members:4:1"); save_resource(role="viewer")
    delete("members:4:1")
    click_menu("members:0:1"); save_resource(member=4,role="viewer")
    # Create/edit/delete workspace, project and board/column resources.
    go("dashboard");heading("Dashboard")
    click_menu("workspaces:0");save_resource(name="Fixture workspace",description="Testing")
    new_card=page.locator("[data-resource-card]").filter(has_text="Fixture workspace")
    expect(new_card).to_be_visible()
    workspace_id=new_card.get_by_role("link",name="Open workspace →").get_attribute("href").split("/")[-1]
    click_menu("workspaces:"+workspace_id);save_resource(name="Fixture workspace edited")
    delete("workspaces:"+workspace_id)
    go("workspace/1");heading("Studio team")
    click_menu("projects:0:1");save_resource(name="Fixture project",description="Testing",status="active",start="2027-01-01",due="2027-01-31")
    card=page.locator("[data-resource-card]").filter(has_text="Fixture project")
    pid=card.get_by_role("link",name="Open project →").get_attribute("href").split("/")[-1]
    click_menu("projects:"+pid);save_resource(name="Fixture project edited")
    delete("projects:"+pid)
    go("project/11");heading("Product launch")
    page.locator("#board-cards-search").fill("Release readiness");expect(page.get_by_text("Delivery board",exact=True)).not_to_be_visible()
    page.locator("#board-cards-search").fill("")
    click_menu("boards:0:11");save_resource(name="Fixture board",description="Testing",visibility="private")
    card=page.locator("[data-resource-card]").filter(has_text="Fixture board")
    bid=card.get_by_role("link",name="Open board →").get_attribute("href").split("/")[-1]
    click_menu("boards:"+bid);save_resource(name="Fixture board edited")
    go("board/"+bid);heading("Fixture board edited")
    click_menu("columns:0:"+bid);save_resource(name="Fixture column",limit="3")
    cid=page.locator("[data-column]").get_attribute("data-column")
    click_menu("columns:"+cid);save_resource(name="Edited column",limit="2")
    delete("columns:"+cid)
    go("project/11");heading("Product launch");delete("boards:"+bid)
    open_board_21()
    assert page.locator("[data-task]").count()==7
    screenshot("board-light")
    # WIP rejection, completed bypass and reopen rejection.
    page.locator('[data-move="101"]').select_option("32")
    expect(page.locator("#board-alert")).to_be_visible()
    assert page.locator('[data-column="31"] [data-task="101"]').count()==1
    page.locator('[data-toggle="103"]').click()
    page.locator('[data-move="101"]').select_option("32")
    assert page.locator('[data-column="32"] [data-task="101"]').count()==1
    page.locator('[data-toggle="103"]').click()
    expect(page.locator("#board-alert")).to_be_visible()
    assert page.locator('[data-task="103"]').get_attribute("data-completed")=="true"
    page.locator('[data-move="107"]').select_option("32")
    page.locator('[data-toggle="107"]').click()
    assert page.locator('[data-task="107"]').get_attribute("data-completed")=="true"
    # Task editor, active WIP and editable comments.
    page.locator('[data-edit="101"]').click()
    expect(page.locator("#task-title")).to_be_focused()
    page.locator("#task-title").fill("Updated fixture task")
    page.locator("#task-assignee").select_option("2")
    page.get_by_role("button",name="Save task").click()
    expect(page.locator('[data-task="101"]').get_by_role("button",name="Updated fixture task")).to_be_visible()
    page.locator('[data-add="31"]').click()
    page.locator("#task-title").fill("Temporary fixture")
    page.get_by_role("button",name="Save task").click()
    assert page.locator("[data-task]").count()==8
    tid=page.locator("[data-task]").filter(has_text="Temporary fixture").get_attribute("data-task")
    delete("tasks:"+tid)
    page.locator('[data-comments="101"]').click()
    expect(page.locator("#comments-dialog")).to_be_visible()
    page.locator("#comment-body").fill("Synthetic discussion test")
    page.locator("#comment-save").click()
    expect(page.get_by_text("Synthetic discussion test",exact=True)).to_be_visible()
    page.locator("#comment-list .list-row").filter(has_text="Synthetic discussion test").get_by_role("button",name="Edit").click()
    page.locator("#comment-body").fill("Edited discussion")
    page.locator("#comment-save").click()
    page.locator("#comment-list .list-row").filter(has_text="Edited discussion").get_by_role("button",name="Delete").click()
    expect(page.get_by_text("Edited discussion",exact=True)).not_to_be_visible()
    page.locator('[data-close="comments-dialog"]').click()
    # Board order and pointer movement; reset to fixture then continue.
    page.locator("#reset").click();heading("Sign in");login();open_board_21()
    page.locator('[data-task="101"]').drag_to(page.locator('[data-column="33"]'),source_position={"x":12,"y":12},target_position={"x":25,"y":350})
    assert page.locator('[data-column="33"] [data-task="101"]').count()==1
    page.locator('[data-reorder="columns:31:1"]').click()
    assert page.locator("[data-column]").first.get_attribute("data-column")=="32"
    page.locator('[data-reorder="columns:31:-1"]').click()
    page.get_by_role("button",name="Detailed",exact=True).click()
    assert page.locator(".board").evaluate("(e)=>e.classList.contains('detailed')")
    page.get_by_role("button",name="Overview",exact=True).click()
    page.locator("#theme").select_option("dark")
    assert page.locator("html").get_attribute("data-theme")=="dark"
    screenshot("board-dark")
    for width in (390,320):
        page.set_viewport_size({"width":width,"height":844})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"),f"Board page overflow at {width}px"
        assert page.locator(".board").evaluate("(e)=>e.scrollWidth>e.clientWidth")
        page.locator(".board").evaluate("(e)=>e.scrollLeft=e.scrollWidth")
        assert page.locator(".board").evaluate("(e)=>e.scrollLeft>0")
        page.locator(".board").evaluate("(e)=>e.scrollLeft=0")
        if width==390:screenshot("board-mobile")
    page.set_viewport_size({"width":1440,"height":1000})
    page.locator("#theme").select_option("light")
    page.get_by_role("link",name="Design system").click();heading("Design system")
    assert page.locator(".swatch").count()==20
    screenshot("design-system")
    go("board/22");heading("Release readiness")
    logout();login(2)
    go("workspace/1");heading("Studio team")
    assert page.locator('[data-resource^="members:"]').count()==0
    expect(page.get_by_text("Only the workspace owner",exact=False)).to_be_visible()
    go("board/22");heading("Release readiness")
    go("dashboard");heading("Dashboard")
    page.locator("[data-notifications]").click();expect(page.get_by_text("You were assigned Verify private board access.")).to_be_visible()
    page.locator("[data-notification-all]").click();expect(page.get_by_text("Read",exact=True)).to_be_visible()
    page.locator('[data-close="resource-dialog"]').first.click()
    logout();login(3)
    go("project/11");heading("Product launch")
    expect(page.get_by_text("Release readiness",exact=True)).not_to_be_visible()
    go("board/22");heading("Page unavailable")
    open_board_21();assert page.locator("[data-edit]").count()==0 and page.locator("[data-add]").count()==0
    page.locator('[data-comments="101"]').click();page.locator("#comment-body").fill("Member comment");page.locator("#comment-save").click()
    expect(page.get_by_text("Member comment",exact=True)).to_be_visible()
    page.locator('[data-close="comments-dialog"]').click();logout();login(4)
    open_board_21();assert page.locator("[data-edit]").count()==0
    go("workspace/2");heading("Page unavailable")
    logout()
    # Public home, sample account registration and empty workspace.
    go("home");heading("Less juggling. More progress.")
    go("register");heading("Create account")
    page.locator('[name="name"]').fill("Fictional Applicant")
    page.locator('[name="email"]').fill("new@example.test")
    page.locator('[name="password"]').fill("demo-only")
    page.locator('[name="confirmation"]').fill("demo-only")
    page.locator("#auth-form button[type=submit]").click()
    heading("Dashboard");expect(page.locator("#workspace-cards-empty")).to_be_visible()
    logout()
    # Anonymous protected deep link; reset has no persistent session.
    page.evaluate("location.hash='board/21'");heading("Sign in")
    page.locator('[data-account="1"]').click();page.locator("#auth-form button[type=submit]").click();heading("Delivery board")
    page.reload();heading("Sign in")
    for width in (390,320):
        page.set_viewport_size({"width":width,"height":844})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"),f"Auth overflow at {width}px"
    page.emulate_media(color_scheme="dark");page.locator("#theme").select_option("system")
    assert page.locator("html").get_attribute("data-theme")=="dark"
    assert not errors,errors
    assert not external,external
    assert not failed,failed
    print("Chromium",browser.version)
    print("PASS: auth/registration/guest gates, all sample roles, workspace/project/board/column/task CRUD, WIP and ordered moves, comments, notifications, private visibility, search, reset, theme and 320/390px layout; no page/failed/external requests")
    browser.close()
