class BasePage:
    def __init__(self, page):
        self.page = page

    def goto(self, url):
        self.page.goto(url)

    def fill(self, selector, value):
        self.page.fill(selector, value)

    def click(self, selector):
        self.page.click(selector)

    def get_text(self, selector):
        return self.page.text_content(selector)

    def wait_for_url(self, pattern):
        self.page.wait_for_url(pattern)

    def screenshot(self, path):
        self.page.screenshot(path=path)