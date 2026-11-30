from selenium import webdriver
from selenium.common import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import time

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://ozh.github.io/cookieclicker/")
wait = WebDriverWait(driver, 30)

try:
    lan_selec = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#langSelect-EN"))
    )
    lan_selec.click()
    print("Language selection found")
except NoSuchElementException:
    print("Language selection not found")




timer = time() + 5

def abbreviated_number(price):
    multipliers = {
        "thousand": 1_000,
        "million": 1_000_000,
        "billion": 1_000_000_000,
        "trillion": 1_000_000_000_000,
        "quadrillion": 1_000_000_000_000_000,
        "quintillion": 1_000_000_000_000_000_000,
        "sextillion": 1_000_000_000_000_000_000_000,
        "septillion": 1_000_000_000_000_000_000_000_000,
        "octillion": 1_000_000_000_000_000_000_000_000_000,
        "nonillion": 1_000_000_000_000_000_000_000_000_000_000,
        "decillion": 1_000_000_000_000_000_000_000_000_000_000_000,
    }
    price = str(price)
    if " " in price:
        number, multiplier = price.split(" ")
        number = float(number.replace(",", ""))
        numeric_price = int(number * multipliers[multiplier.lower()])
        return numeric_price
    return int(price.replace(",", "").replace(".", ""))



while True:
    #clicking the cookie
    try:
        bigcookie = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "#bigCookie"))
        )
        bigcookie.click()
    except StaleElementReferenceException:
        continue

    if time() > timer:
        timer = time() + 5
        products= driver.find_elements(By.CSS_SELECTOR, "#products .product")
        upgrades= driver.find_elements(By.CSS_SELECTOR, "#upgrades .upgrade")

        #Getting data from products 
        product_data = {}
        for product in products:
            try:
                display_text = product.find_element(By.CSS_SELECTOR, ".content .title").get_attribute("textContent")
                
                product_id = product.get_attribute("id")
                product_class = product.get_attribute("class")
                product_enabled = "enabled" in product_class 
                raw_price = str(product.find_element(By.CSS_SELECTOR, ".price").get_attribute("textContent").replace(",", ""))
                price = abbreviated_number(raw_price)
                
                product_data[f"{display_text}"] = {}
                product_data[f"{display_text}"].update({"product_id": product_id, "product_class": product_class, "display_text": display_text, "product_enabled": product_enabled, "price": price})

            except (NoSuchElementException, StaleElementReferenceException):
                continue
        for product in product_data:
            if product_data[product]["product_enabled"]:
                print(f"Product: {product_data[product]['product_id']}, Class: {product_data[product]['product_class']}, Display Text: {product_data[product]['display_text'] }, Enabled: {product_data[product]['product_enabled']}")


        #buy best product and upgrade
        try:
            best_upgrade = None
            for upgrade in reversed(upgrades):
                if "enabled" in upgrade.get_attribute("class"):
                    best_upgrade = upgrade
                    break
            if best_upgrade:
                upgrade_id = best_upgrade.get_attribute("id")
                best_upgrade.click()
                print(f"Bought upgrade: {upgrade_id}")

            
            highest_price = 0
            best_item = None
            for product in product_data:
                if product_data[product]["product_enabled"] and product_data[product]["price"] > highest_price:
                    highest_price = product_data[product]["price"]
                    best_item = driver.find_element(By.ID, product_data[product]["product_id"])

            if best_item:
                print(f"Bought item: {best_item.get_attribute('id')} at price: {highest_price}")
                best_item.click()
                
            for product in product_data:
                    if product_data[product]["product_enabled"]:
                        print(f"Product: {product_data[product]['product_id']}, Class: {product_data[product]['product_class']}, Display Text: {product_data[product]['display_text'] }, Enabled: {product_data[product]['product_enabled']}")
                

        except (NoSuchElementException):
            print("Couldn't find anything to buy")
        except (StaleElementReferenceException):
            print("Stale element reference exception occurred while trying to buy an item or upgrade.")
        except (ValueError):
            print("ValueError occurred while processing product data.")






