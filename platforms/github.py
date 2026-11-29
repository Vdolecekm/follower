from playwright.sync_api import sync_playwright

def get_gh_acc(username):
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=True)
        page = browser.new_page(locale="en-US")
        response = page.goto(f"https://www.github.com/{username}/")
        page.wait_for_timeout(4000)
        text = page.inner_text("body")
        browser.close()

        if response.status == 404:
            result = "[-] Github was not found!"
        elif response.status == 200:
            result = f"[+] GitHub was found! -> https://github.com/{username}"

        return result