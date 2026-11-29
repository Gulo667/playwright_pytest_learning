#Launch Chromium with headless=False.

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)

    #Navigate to the login page.

    page=browser.new_page()
    page.goto("https://practicetestautomation.com/practice-test-login/")

    #Locate the username using CSS.
    #surname=page.locator("#username")
    surname=page.locator("[name='username']")

    #Check whether the username is visible and enabled.

    print("surname visible: ", surname.is_visible())
    print("username is enabled: ", surname.is_enabled())

    #Print its type attribute.

    print("username attribute type: ", surname.get_attribute("type"))

    #Fill in student.

    surname.fill("student")

    #Locate the password using CSS.

    password=page.locator("[name='password']")

    #Fill in Password123.

    password.fill("Password123")

    #Locate the Submit button using get_by_role().

    submit_button=page.get_by_role(
        "button", name='Submit'
    )

    #Print how many Submit buttons were found.

    print("button submit count: ", submit_button.count())

    #Click Submit.

    submit_button.click()

    #Retrieve and print the success message using .inner_text().

    success_message=page.locator("h1")
    print(success_message.inner_text())

    #Take a screenshot after successful login.

    page.screenshot(path="screenshots/successfull_login.png")

    browser.close()


"""
corrections:
1: try to name your variable the same way as you're looking for, for example username instead of surname
"""