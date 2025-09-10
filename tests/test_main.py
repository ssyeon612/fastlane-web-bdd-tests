from pytest_bdd import scenario, given, then

@scenario("features/main.feature", "메인 페이지가 정상적으로 열린다")
def test_main_page_opens():
    pass

@given("메인 페이지에 접속한다")
def visit_main_page(page):
    from pages.main_page import MainPage
    MainPage(page).goto()

@then("메인 페이지 제목이 보여야 한다")
def verify_main_title(page):
    from pages.main_page import MainPage
    assert MainPage(page).is_title_visible()
