
class LoginPage:
    
    def __init__(self, page):
        self.page = page

        self.username = self.page.locator("#username")
        self.password = self.page.locator("#password")
        self.submit_btn = self.page.get_by_role("button", name="Submit")
        self.error_message = self.page.locator("#error")
        self.successful_message = self.page.locator("h1")
        self.logout_link = self.page.get_by_role("link", name="Log out")
        self.login_url = "https://practicetestautomation.com/logged-in-successfully/"


    def open_login(self):
        self.page.goto("https://practicetestautomation.com/practice-test-login/")

    def login(self, username_input, password_input):
        self.username.fill(username_input)
        self.password.fill(password_input)
        self.submit_btn.click()
