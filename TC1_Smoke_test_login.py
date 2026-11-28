"""
Launch Chromium.
Navigate to the login page.
Locate the username and password using CSS.
Verify that both fields are visible using assertions.
Fill in the credentials.
Verify that the username field contains student using to_have_value().
Locate Submit using get_by_role().
Verify that Submit is enabled.
Click Submit.
Verify that the success heading is visible.
Verify that the heading contains the expected text using to_have_text().
Verify that the Logout button is visible.
Take a screenshot after successful login.
Close the browser.
"""
from playwright.sync_api import sync_playwright
from playwright.sync_api import expect
import time

#Launch Chromium.
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)

    #Navigate to the login page.
    page=browser.new_page()
    page.goto("https://practicetestautomation.com/practice-test-login/")

    #Locate the username and password using CSS.
    username=page.locator("[name='username']")
    password=page.locator("[name='password']")

    #Verify that both fields are visible using assertions.
    print(" username visible: ", expect(username).to_be_visible())
    print("password to be visible: ", expect(password).to_be_visible())

    #Fill in the credentials.
    username.fill("student")
    password.fill("Password123")

    #Verify that the username field contains student using to_have_value().
    print("the username field contains student as the value:", expect(username).to_have_value("student"))

    #Locate Submit using get_by_role().
    submit_button=page.get_by_role(
        "button", name="Submit"
    )

    #Verify that Submit is enabled.
    print("Submit button is enabled: ", expect(submit_button).to_be_enabled())

    #Click on submit buttom
    submit_button.click()

    #Verify that the success heading is visible
    success_heading=page.locator("h1")
    print("success heading is visible: ", expect(success_heading).to_be_visible())

    #Verify that the heading contains the expected text using to_have_text().
    expected_text="Logged In Successfully"
    actual_text=success_heading.inner_text()
    print("heading includes expected text: ", expect(success_heading).to_have_text(expected_text))

    #Verify that the Logout button is visible.
    #logout_button=page.locator("[name='Logout']") - so this here is not A BUTTON, IT'S A LINK
    logout_link=page.get_by_role("link", name="Log out")
    print("logout button is visible: ", expect(logout_link).to_be_visible())

    #check theat url ahs been changed after logging in
    expected_url="https://practicetestautomation.com/logged-in-successfully/"
    print("url ahs been changed: ", expect(page).to_have_url(expected_url), " URL: ", page.url)

    #Take a screenshot after successful login.
    page.screenshot(path="screenshots/successful_login.png")

    #Close the browser.
    browser.close()

    #NOTENOTENOTE
    
"""
MAYBEEE CREATE A FUNCTION WHERE IF THE ASSERTION RETURNS nONE - YOU RETURN TRUE
some fuction with insert variable for the value ... blabla
for the investigation of a place u want to test you can select it in Elements in inspector, then go to console and use $0 for whole details, $0.tagName, outerHTML, getAttribute("href) and etc.
don't print assertions - :
expect(username).to_be_visible()
print("Username visibility: PASS")

"""

