class MainPage:
    def __init__(self, page):
        self.page = page
        self.title = page.locator("h1")  # 사이트에 맞는 메인 타이틀 요소 선택자

    def goto(self):
        self.page.goto("https://www.yeoshin.co.kr")  # 원하는 메인 페이지 URL

    def is_title_visible(self):
        return self.title.is_visible()
