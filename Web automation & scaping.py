from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv


#CONFIGURATION
URL = 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html'

# #Launch Chrome
# driver = webdriver.Chrome(service = Service(ChromeDriverManager().install()))
#
# #Load page
# driver.get(URL)
# wait = WebDriverWait(driver, 15)
#
# #SCRAPE PRODUCT DATA
# title = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '.product_main h1'))).text
#
# price = driver.find_element(By.CSS_SELECTOR, '.price_color').text
# availability = driver.find_element(By.CSS_SELECTOR, '.availability').text.strip()
# description = driver.find_element(By.CSS_SELECTOR, '#product_description ~ p').text
# format_descrip = description.replace('.', '\n')
# #PRINT RESULT
# print(f'TITLE: , {title}')
# print(f'PRICE: , {price}')
# print(f'AVAILABILITY: , {availability}')
# print(f'PRODUCT DESCRIPTION: ,{format_descrip}')
#
# #SAVE TO CSV
# with open("product_data.csv", 'w', newline = '', encoding = 'utf-8') as f:
#     writer = csv.writer(f)
#     writer.writerow(['TITLE', 'PRICE', 'AVAILABILITY', 'PRODUCT DESCRIPTION'])
#     writer.writerow([title, price, availability, format_descrip])
#
# driver.quit()
# print("Saved to product_data.csv")
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import csv
#
# URL = 'https://scrapeme.live/shop/Bulbasaur/'
#
# driver = webdriver.Chrome(service = Service(ChromeDriverManager().install()))
# driver.get(URL)
# wait = WebDriverWait(driver, 15)
#
# title = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'h1.product_title.entry-title'))).text
# price = driver.find_element(By.CSS_SELECTOR, 'p.price span.amount').text
# description = driver.find_element(By.CSS_SELECTOR, '#tab-description').text
# related_prod = driver.find_elements(By.CSS_SELECTOR, 'section.related.products h2.woocommerce-loop-product__title')
#
# # for el in related_prod:
# #     print(el.text)
#
# related_name = [el.text for el in related_prod]
#
# # for name in related_name:
# #     print(name)
#
# grouped_name = [name for name in related_name]
#
# related_combined = ', '.join(grouped_name)
#
# print(f'TITLE: {title}')
# print(f'PRICE: {price}')
# print(f'RELATED PRODUCTS: {related_combined}')
# print(f'DESCRIPTION: {description}')
#
# #SAVE TO CSV
# with open("scrap_me.csv", 'w', newline = '', encoding = 'utf-8') as f:
#     writer = csv.writer(f)
#     writer.writerow(['TITLE', 'PRICE', 'RELATED PRODUCTS', 'DESCRIPTION'])
#     writer.writerow([title, price, related_prod, description])
#
#
# driver.quit()
# print("Saved to scrap_me.csv")

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv

URL ='https://www.balmainhair.us/limited-edition-pince-a-cheveux-extra-small-cosmic-sapphire.html'
driver = webdriver.Chrome(service = Service(ChromeDriverManager().install()))
driver.get(URL)
wait = WebDriverWait(driver, 15)

title = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'meta[property="og:title"]')))
title_text = title.get_attribute('content')

print(title_text)
