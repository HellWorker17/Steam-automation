from steam_page import GameStorePage, MarketPage

def test_game_price(page):
    print("\nОткрываю страницу игры 007 First Light...")
    game_page = GameStorePage(page)
    game_page.open("https://store.steampowered.com/app/3768760/007_First_Light/")
    
    page.wait_for_timeout(3000) 
    
    price = game_page.get_price()
    print(f"💰 ТЕКУЩАЯ ЦЕНА ИГРЫ: {price}")


def test_skin_price(page):
    print("\nОткрываю торговую площадку...")
    market_page = MarketPage(page)
    market_page.open("https://steamcommunity.com/market/listings/730/G180720880A3004?category_Type=CSGO_Type_Rifle")
    
    page.wait_for_timeout(5000) 
    
    normal = market_page.get_normal_price()
    souvenir = market_page.get_souvenir_price()
    
    print(f"🔫 Цена обычного АК: {normal}")
    print(f"✨ Цена сувенирного АК: {souvenir}")