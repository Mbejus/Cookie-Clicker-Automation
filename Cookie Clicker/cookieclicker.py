from time import time
from selenium import webdriver

from pages.cookieclicker_pages import CookiePage  
from logic.game_logic import check_upgrade_enabled, check_best_product

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://ozh.github.io/cookieclicker/")

cookie_page = CookiePage(driver)
#Select language
cookie_page.language_selection()

timer = time() + 5

while True:
    #clicking the cookie
    cookie_page.click_cookie()
        
    if time() > timer:
        timer = time() + 5

        #Buy best upgrade
        upgrades = cookie_page.get_upgrades_list()
        enabled_upgrade =check_upgrade_enabled(upgrades)
        if enabled_upgrade:
            cookie_page.click_best_upgrade(enabled_upgrade["upgrade_id"])

        #Buy best product
        buildings = cookie_page.get_buildings_list()
        best_product = check_best_product(buildings)
        if best_product:
            cookie_page.click_best_product(best_product)