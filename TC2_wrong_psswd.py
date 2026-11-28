"""
Launch Chromium with headless=False.
Navigate to the login page.
Locate the username using CSS.
Locate the password using CSS.
Check that both fields are visible and enabled.
Fill in the test data - student, WrongPassword123
Locate the Submit button using get_by_role().
Click Submit.
Locate the error message. You'll need to inspect the HTML yourself!
Retrieve and print the error message using .inner_text().
Take a screenshot showing the failed login.
Close the browser."""

from playwright.sync_api import sync_playwright
from playwright.sync_api import expect
import time 

with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)

    page=browser.new_page()
    page.goto("https://practicetestautomation.com/practice-test-login/")

    username=page.locator("[name='username']")
    password=page.locator("#password")

    print("username visible", username.is_visible(), "  username enabled: ", username.is_enabled())
    print("password visible: ", password.is_visible(), "  password enabled:", password.is_enabled())

    username.fill("student")
    password.fill("WrongPassword123")

    submit_button=page.get_by_role(
        "button", name="Submit"
    )
    submit_button.click()

    #time.sleep(2) - no need because assertion expect waits automatically

    expected_error_message="Your password is invalid!"
    error_message=page.locator("#error")
    actual_error_message=error_message.inner_text()
    print("displayed error message: ", actual_error_message)
 #   if actual_error_message==expected_error_message:
 #       print("test status: PASSED - The expected error has been displayed.")
 #   else:
 #       print("test status: FAILED - The error message is either different or not displayed correctly")

    expect(error_message).to_have_text(expected_error_message)

    page.screenshot(path="screenshots/TC1_wrong_psswd.png")

    browser.close()
