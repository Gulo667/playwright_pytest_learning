import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage


def test_successful_login(page):
        login_page = LoginPage(page)
        login_page.open_login()

        login_page.login("student", "Password123")

        expect(login_page.successfull_message).to_have_text("Logged In Successfully")
        expect(login_page.logout_button).to_be_visible()
        expect(page).to_have_url(login_page.login_url)


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        (
                "student", 
                "WrongPassword123",
                "Your password is invalid!"
        ),
        (
                "wrongusername", 
                "Password123",
                "Your username is invalid!"
        ),
        (
                "wrongusername",
                "WrongPassword123",
                "Your username is invalid!"
        )
    ]
)

def test_invalid_login(page, username, password, expected_error):
        login_page = LoginPage(page)
        login_page.open_login()

        login_page.login(username, password)

        expect(login_page.error_message).to_be_visible()
        expect(login_page.error_message).to_have_text(expected_error)

