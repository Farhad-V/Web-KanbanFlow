"""Optional Chromium smoke verification of the isolated prototype; not application E2E."""
from pathlib import Path
import argparse
import os
from playwright.sync_api import sync_playwright, expect

parser = argparse.ArgumentParser()
parser.add_argument("--screenshots", action="store_true", help="Refresh committed preview screenshots")
args = parser.parse_args()
root = Path(__file__).resolve().parent
url = (root / "index.html").as_uri()
screens = root / "screenshots"
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None, args=["--no-sandbox", "--disable-dev-shm-usage"])
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1, reduced_motion="reduce")
    errors = []
    external = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("request", lambda request: external.append(request.url) if request.url.startswith(("http://", "https://")) else None)
    page.goto(url + "#board")
    expect(page.get_by_role("heading", name="Delivery board")).to_be_visible()
    assert page.locator("[data-task]").count() == 7
    assert page.get_by_text("delivery-board · Created by Farhad Valizadegan · Dec 28, 2026").is_visible()
    if args.screenshots:
        page.screenshot(path=str(screens / "board-light.jpg"), type="jpeg", quality=86, full_page=True)
    # Reject an active task move into a full lane; then make capacity available.
    page.locator('[data-move="101"]').select_option("progress")
    assert page.locator("#board-alert").is_visible()
    assert page.locator('[data-column="backlog"] [data-task="101"]').count() == 1
    page.locator('[data-toggle="103"]').click()
    page.locator('[data-move="101"]').select_option("progress")
    assert page.locator('[data-column="progress"] [data-task="101"]').count() == 1
    page.locator('[data-toggle="103"]').click()
    assert page.locator("#board-alert").is_visible()
    assert page.locator('[data-task="103"]').get_attribute("data-completed") == "true"
    # Completed tasks may move into a full lane; completing/reopening obeys active-only WIP.
    page.locator('[data-move="107"]').select_option("progress")
    assert page.locator('[data-column="progress"] [data-task="107"]').count() == 1
    page.locator('[data-toggle="107"]').click()
    assert page.locator('[data-task="107"]').get_attribute("data-completed") == "true"
    # Task editor, field state, focus restoration.
    page.locator('[data-edit="101"]').click()
    assert page.locator("#task-dialog").is_visible()
    page.locator("#task-title").fill("Updated fixture task")
    page.locator("#task-priority").select_option("High")
    page.get_by_role("button", name="Save task").click()
    assert page.locator('[data-task="101"]').get_by_role("button", name="Updated fixture task").is_visible()
    page.locator('[data-add="backlog"]').click()
    page.locator("#task-title").fill("Temporary fixture")
    page.get_by_role("button", name="Save task").click()
    assert page.locator("[data-task]").count() == 8
    page.locator("#reset").click()
    assert page.locator("[data-task]").count() == 7
    # Drag across lanes is optional; the select above is the keyboard-friendly alternative.
    source = page.locator('[data-task="101"]')
    target = page.locator('[data-column="review"]')
    source.drag_to(target)
    assert page.locator('[data-column="review"] [data-task="101"]').count() == 1
    page.locator("#reset").click()
    page.get_by_role("button", name="Detailed", exact=True).click()
    assert page.locator(".board").evaluate("(el) => el.classList.contains('detailed')")
    page.get_by_role("button", name="Overview", exact=True).click()
    # Theme mode and visual design token specimen.
    page.locator("#theme").select_option("dark")
    assert page.locator("html").get_attribute("data-theme") == "dark"
    if args.screenshots:
        page.wait_for_timeout(5600)
        page.screenshot(path=str(screens / "board-dark.jpg"), type="jpeg", quality=85, full_page=True)
    page.get_by_role("link", name="Design system").click()
    expect(page.get_by_role("heading", name="Design system")).to_be_visible()
    assert page.locator(".swatch").count() == 20
    page.locator("#theme").select_option("light")
    if args.screenshots:
        page.screenshot(path=str(screens / "design-system.jpg"), type="jpeg", quality=86, full_page=True)
    page.get_by_role("link", name="Workspaces", exact=True).first.click()
    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()
    expect(page.get_by_text("Welcome back, Farhad Valizadegan.")).to_be_visible()
    expect(page.locator(".account .avatar")).to_have_text("FV")
    page.locator("#workspace-search").fill("nothing matches")
    assert page.get_by_text("No workspace matches your search. Clear the query.").is_visible()
    assert not page.locator("#workspace-cards .card").is_visible()
    page.locator("#workspace-search").fill("")
    page.get_by_role("link", name="Open workspace", exact=True).click()
    expect(page.get_by_role("heading", name="Studio team")).to_be_visible()
    expect(page.locator("#content").get_by_text("Farhad Valizadegan", exact=True)).to_be_visible()
    if args.screenshots:
        page.screenshot(path=str(screens / "workspace.jpg"), type="jpeg", quality=84, full_page=True)
    page.get_by_role("link", name="Open project →", exact=True).click()
    expect(page.get_by_role("heading", name="Product launch")).to_be_visible()
    page.get_by_role("link", name="Open delivery board").click()
    expect(page.get_by_role("heading", name="Delivery board")).to_be_visible()
    # Responsive layout: only the board lane track may horizontally overflow.
    for width in (390,320):
        page.set_viewport_size({"width":width,"height":844})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), f"Page overflow at {width}px"
        assert page.locator(".board").evaluate("(el) => el.scrollWidth > el.clientWidth")
        page.locator(".board").evaluate("(el) => el.scrollLeft = el.scrollWidth")
        assert page.locator(".board").evaluate("(el) => el.scrollLeft > 0")
        page.locator(".board").evaluate("(el) => el.scrollLeft = 0")
        if args.screenshots and width==390:
            page.screenshot(path=str(screens / "board-mobile.jpg"), type="jpeg", quality=86, full_page=True)
    # No external services/real user data are needed and all fixture interactions reset.
    assert not errors, errors
    assert not external, external
    print(f"Chromium: {browser.version}")
    print("PASS: navigation, search/empty, WIP move/reopen rejection, completed-task movement, editor/add/reset, pointer drag, board view, theme/specimens, 390/320 px layout, no page/remote-request errors")
    browser.close()
