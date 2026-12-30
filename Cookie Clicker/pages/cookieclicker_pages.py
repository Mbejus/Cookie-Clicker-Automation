from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException

from helpers.price_parser import abbreviated_number

class CookiePage:
  def __init__(self, driver):
    self.driver = driver
    self.wait = WebDriverWait(self.driver, 30)
    self.big_cookie = None

  def language_selection(self):
    try:
      lan_selec = self.wait.until(
          EC.visibility_of_element_located((By.CSS_SELECTOR, "#langSelect-EN"))
      )
      lan_selec.click()
      print("Language selection found")
    except NoSuchElementException:
      print("Language selection not found")

    
  def get_big_cookie(self):
    try:
      return self.wait.until(EC.visibility_of_element_located((By.ID, "bigCookie")))
    except( NoSuchElementException, StaleElementReferenceException):
      print("Big cookie not found")
      return None

  def click_cookie(self):
    try:
      if self.big_cookie is None:
        self.big_cookie = self.get_big_cookie()

      self.big_cookie.click()

    except (NoSuchElementException, StaleElementReferenceException):
      self.big_cookie = self.get_big_cookie()
      self.big_cookie.click()

  def get_buildings_list(self):
    products= self.driver.find_elements(By.CSS_SELECTOR, "#products .product")

    #Getting data from products 
    product_data = {}
    for product in products:
      try:
        display_text = product.find_element(By.CSS_SELECTOR, ".content .title").get_attribute("textContent")
        
        product_id = product.get_attribute("id")
        product_class = product.get_attribute("class")
        product_enabled = "enabled" in product_class 
        raw_price = str(product.find_element(By.CSS_SELECTOR, ".price").get_attribute("textContent"))
        price = abbreviated_number(raw_price)
        
        
        product_data[display_text] = {
          "product_id": product_id, 
          "product_class": product_class, 
          "display_text": display_text, 
          "product_enabled": product_enabled, 
          "price": price
        }
        
      except (NoSuchElementException, StaleElementReferenceException, ValueError):
            continue
    return product_data

  def click_best_product(self, product_id):
     self.driver.find_element(By.ID, product_id).click()



  def get_upgrades_list(self):
    upgrades= self.driver.find_elements(By.CSS_SELECTOR, "#upgrades .upgrade")

    #Getting data from upgrades
    upgrade_data = {}
    for upgrade in upgrades:
      try:
        display_text = upgrade.find_element(By.CSS_SELECTOR, ".content .title").get_attribute("textContent")
        
        upgrade_id = upgrade.get_attribute("id")
        upgrade_class = upgrade.get_attribute("class")
        upgrade_enabled = "enabled" in upgrade_class 
        raw_price = str(upgrade.find_element(By.CSS_SELECTOR, ".price").get_attribute("textContent").replace(".", ""))
        price = abbreviated_number(raw_price)
        
        upgrade_data[display_text] = {
          "upgrade_id": upgrade_id, 
          "upgrade_class": upgrade_class,
          "display_text": display_text,
          "upgrade_enabled": upgrade_enabled,
          "price": price
          }
        
      except (NoSuchElementException, StaleElementReferenceException, ValueError):
            continue

    return upgrade_data

  def click_best_upgrade(self, upgrade_id):
    self.driver.find_element(By.ID, upgrade_id).click()
