from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
   driver.get("https://www.python.org")
   search_bar = driver.find_element(By.ID, "id-search-field")
   print(search_bar.tag_name)
   print(search_bar.get_attribute("placeholder"))
   all_links = driver.find_elements(By.TAG_NAME, "a")
   print(len(all_links))
   navigation = driver.find_element(By.CSS_SELECTOR, ".meta-navigation")
   print(navigation.tag_name)
   print(navigation.get_attribute("class"))
finally:
   driver.quit()