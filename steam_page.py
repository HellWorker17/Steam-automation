class GameStorePage:
    def __init__(self, page):
        self.page = page
        self.price_element = page.locator("div.discount_final_price").first

    def open(self, url):
        self.page.goto(url, wait_until="domcontentloaded")

    def get_price(self):
        return self.price_element.inner_text()


class MarketPage:
    def __init__(self, page):
        self.page = page
        self.normal_price = page.locator('span[title="Обычный"]').first
        self.souvenir_price = page.locator('span[title="Сувенирный"]').first

    def open(self, url):
        self.page.goto(url, wait_until="domcontentloaded")

    def get_normal_price(self):
        return self.normal_price.inner_text()

    def get_souvenir_price(self):
        return self.souvenir_price.inner_text()