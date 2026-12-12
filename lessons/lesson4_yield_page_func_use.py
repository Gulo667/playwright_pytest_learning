from playwright.sync_api import expect

#Use conftest - page function for yielding the page 

def test_successful_login(page):
        page.goto("https://practicetestautomation.com/practice-test-login/")

        username=page.locator("#username")
        password=page.locator("#password")

        username.fill("student")
        password.fill("Password123")

        page.get_by_role("button", name="Submit").click()

        expect(page.locator("h1")).to_have_text("Logged In Successfully")
        expect(page.get_by_role("link", name="Log out")).to_be_visible()
        expect(page).to_have_url("https://practicetestautomation.com/logged-in-successfully/")


def test_invalid_password(page):
        page.goto("https://practicetestautomation.com/practice-test-login/")

        username_input=page.locator("[name='username']")
        password_input=page.locator("#password")

        username_input.fill("student")
        password_input.fill("WrondPassword123")
        page.get_by_role("button", name="Submit").click()

        error_message=page.locator("#error")

        expect(error_message).to_be_visible()
        expect(error_message).to_have_text("Your password is invalid!")



def test_invalid_username(page):
        page.goto("https://practicetestautomation.com/practice-test-login/")

        username=page.locator("[name='username']")
        password=page.locator("#password")
        submit_button=page.get_by_role("button", name="Submit")

        username.fill("wrongusername")
        password.fill("Password123")
        submit_button.click()

        expect(page.locator("#error")).to_be_visible()
        expect(page.locator("#error")).to_have_text("Your username is invalid!")
