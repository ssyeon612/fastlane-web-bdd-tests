from pytest_bdd import scenario, given, when, then, parsers
from pages.login_page import LoginPage

@scenario("features/login.feature", "유효한 자격으로 로그인하면 마이페이지 진입에 성공한다")


@given("메인 페이지에 접속한다")
def step_open_main(page):
    LoginPage(page).goto()

@when("마이페이지로 이동한다")
def step_go_mypage(page):
    LoginPage(page).go_to_my_page()

@when(parsers.parse('"{btn}" 버튼을 클릭한다'))
def step_click_button(page, btn: str):
    LoginPage(page).click_button_by_name(btn)

@when(parsers.parse('"{choice}"을(를) 선택한다'))
def step_select_choice(page, choice: str):
    LoginPage(page).click_button_by_name(choice)

@when(parsers.parse('"{method}" 방식을 선택한다'))
def step_select_method(page, method: str):
    LoginPage(page).click_button_by_name(method)

@when(parsers.parse('아이디 "{user_id}"와 비밀번호 "{user_pw}"로 로그인한다'))
def step_login(page, user_id: str, user_pw: str):
    LoginPage(page).login_with_credentials(user_id, user_pw)

@then("마이페이지가 보여야 한다")
def step_mypage_visible(page):
    assert LoginPage(page).is_my_page_visible()