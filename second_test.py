from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)

    page=browser.new_page()
    page.goto("https://practicetestautomation.com/practice-test-login/")

    #locate username
    username=page.locator("#username")

    print("username count: ", username.count())
    print("username visible: ", username.is_visible())
    print("username enabled: ", username.is_enabled())

    #fill username
    username.fill("student")
    
    #password handle
    password=page.locator("#password")
    password.fill("Password123")

    #locate and click submit
    submit_buttom=page.get_by_role(
        "button", name="Submit"
    )
    

    print("Submit button count: ", submit_buttom.count())
    #click on the button
    submit_buttom.click()

    #Inspect resulting page - title
    print("Page title: ", page.title())

    #close the browser
    browser.close()