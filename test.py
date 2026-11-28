from playwright.sync_api import sync_playwright

def get_fb_acc(username):
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=True)
        page = browser.new_page(locale="en-US")
        page.goto(f"https://www.facebook.com/{username}/")
        page.wait_for_timeout(4000)
        text = page.inner_text("body")
        browser.close()

        if "accounts/login" in page.url:
            result = "[-] Request could not proceed!"
        elif "This content isn't available right now" in text:
            result = text
        else:
            result = f"[+] Facebook was found! -> https://facebook.com/{username}"

        return result

print(get_fb_acc("spsbv.cz456456"))