from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def goto(self):
        self.page.goto("https://www.yeoshin.co.kr", wait_until="domcontentloaded")

    # == 액션 ==
    def go_to_my_page(self):
        self.page.get_by_role("link", name="마이 마이").first.click()

    def click_button_by_name(self, name: str):
        self.page.get_by_role("button", name=name).click()
    
    def login_with_credentials(self, user_id: str, user_pw: str):
        self.page.get_by_role("textbox", name="아이디 입력").fill(user_id)
        self.page.get_by_role("textbox", name="비밀번호 입력").fill(user_pw)
        self.page.get_by_role("button", name="로그인 하기").click()

    # == 검증 ==
    def is_mypage_visible(self) -> bool:
        # TODO: 검증 로직
        pass