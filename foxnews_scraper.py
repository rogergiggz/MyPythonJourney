# # import requests
# # from bs4 import BeautifulSoup
# # url = "https://www.foxnews.com/"
# # response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
# # soup = BeautifulSoup(response.text, "html.parser")
# # headlines = soup.find_all("h2", class_="title")
# # print("FOX NEWS HEADLINES:\n")
# # for h in headlines:
# #     text = h.get_text(strip=True)
# #     if text:
# #         print("-", text)
# #
# # #Browser Automation with Selenium
# # from selenium import webdriver
# # from selenium.webdriver.common.by import By
# # driver = webdriver.Chrome()
# # driver.get('https://www.foxnews.com')
# # headlines = driver.find_elements(By.TAG_NAME, 'h2')
# # for h in headlines:
# #     print(h.text)
# #
# # driver.quit()
# #
# # from selenium import webdriver
# # from selenium.webdriver.common.by import By
# # import csv
# # import time
# # driver = webdriver.Chrome()
# # driver.get('https://practicetestautomation.com/practice-test-login/')
# # time.sleep(2)
# # username_field = driver.find_element(By.ID, "username")
# # password_field = driver.find_element(By.ID, "password")
# # login_button = driver.find_element(By.ID, "submit")
# #
# # username_field.send_keys("student")
# # password_field.send_keys("Password123")
# # login_button.click()
# #
# # time.sleep(2)
# # #driver.quit()
# #
# #
# # message = driver.find_element(By.CLASS_NAME, 'post-title').text
# # body_text = driver.find_element(By.TAG_NAME, "p").text
# #
# # with open('output.csv', 'w', newline = '', encoding = 'utf-8') as f:
# #     writer = csv.writer(f)
# #     writer.writerow(["Title", "Body"])
# #     writer.writerow([message, body_text])
# #
# # driver.quit()
# # print('Saved to output.csv')
#
# #ADVANCED SCRIPT
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager
# import csv
# import traceback
#
# # CONFIGURATION SECTION --> These just store important information
# URL = "https://practicetestautomation.com/practice-test-login/"
# USERNAME = "student"
# PASSWORD = "Password123"
# CSV_FILE = 'output.csv'
#
# options = webdriver.ChromeOptions()
# # we use this as a way to customize Chrome's behavior
# options.add_argument('--start-maximized')
# #--start-maximized: Opens chrome in full screen
# options.add_argument('--disable-blink-features = AutomationControlled')
# #Helps hide the fact that you're using automation — prevents sites from blocking Selenium.
#
# service = Service(ChromeDriverManager().install())
# driver = webdriver.Chrome(service=service, options=options)
# #chromeDriver auto-detected. Automatically finds installed ChromeDriver — no downloading needed
# #driver = webdriver.Chrome(...)
# #This actually OPENS CHROME.
#
# try:
#     print('opening page...')
#     driver.get(URL)
#
#     #WAIT OBJECT
#     wait = WebDriverWait(driver, 10)
#
#     # This means:
#     # -->“wait UP TO 10 seconds for something to appear”
#     # -->prevents your script from breaking on slow websites
#
#     #LOGIN PHASE
#     print('finding login elements...')
#     username_field = wait.until(EC.presence_of_element_located((By.ID, 'username')))
#     #“Wait until the username input box appears.”
#     password_field = driver.find_element(By.ID, "password")
#     #Find the password box.
#     login_button = driver.find_element(By.ID, "submit")
#     #Find the login button.
#
#     #ENTERING CREDENTIALS
#     print('entering credentials...')
#     username_field.send_keys(USERNAME)
#     password_field.send_keys(PASSWORD)
#     login_button.click()
#
#     # send_keys() types into the box
#     # .click() presses the button
#     # This logs you in
#
#     #WAIT FOR POST-LOGIN PAGE
#     print('waiting for confirmation page...')
#     message_element = wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'post-title')))
#     message = message_element.text
#     #EC => Expected Conditions
#     # The website shows a “Login successful” message.
#     # We:
#     # Wait for the message to appear
#     # Grab its text
#
#     #NOW GRAP THE BODY TEXT
#     body_element = wait.until(EC.presence_of_element_located((By.TAG_NAME, 'p')))
#     body_text = body_element.text
#     #Herein, we scrape the paragraph on the page
#
#     #WRITE TO CSV
#     with open(CSV_FILE, 'w', newline ='', encoding = 'utf-8') as f:
#         writer = csv.writer(f)
#         writer.writerow(['Title', 'Body'])
#         writer.writerow([message, body_text])
#
# #ERROR HANDLING
# except Exception as e:
#     print("\nERROR OCCURRED")
#     print(e)
#     print("\nSTACK TRACE:")
#     traceback.print_exc()
# # If anything breaks:
# # print the error
# # print full details
# # help you debug
#
# #CLOSING THE BROWSER
# # finally:
# #     print("\nClosing browser...")
# #     driver.quit()
# #
# # # Even if the script breaks, Selenium always closes Chrome.
# # # No leftover browsers running.
# #
# # #FULL SELENIUM SCRAPING USING A REAL WEBSITE
# # from selenium import webdriver
# # from selenium.webdriver.common.by import By
# # from selenium.webdriver.chrome.service import Service
# # from selenium.webdriver.support.ui import WebDriverWait
# # from selenium.webdriver.support import expected_conditions as EC
# # from webdriver_manager.chrome import ChromeDriverManager
# # import csv
# # import time
# # import traceback
# #
# # #CONFIGURATION
# # URL = 'https://www.powwow.store/collections/all'
# # CSV_FILE = 'powwow_products.csv'
# #
# # options = webdriver.ChromeOptions()
# # options.add_argument('--start-maximized')
# # options.add_argument('--disable-blink-features = AutomationControlled')
# # #service = Service(ChromeDriverManager().install())
# # driver = webdriver.Chrome(service = Service(ChromeDriverManager().install()), options = options)
# #
# # wait = WebDriverWait(driver, 15)
# #
# # try:
# #     print("[1] Opening website...")
# #     driver.get(URL)
# #
# # # STEP 2 — SCROLL TO LOAD PRODUCTS
# #     print("[2] Scrolling page to load products...")
# #     driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);")
# #     time.sleep(3)
# #
# # # SELECTOR FOR SHOPIFY HOMEPAGE PRODUCT CARDS
# #     print("[3] Locating product cards...")
# #     products = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.card-wrapper")))
# #     print(f"Found {len(products)} products")
# #
# #     data = []
# #     for product in products:
# #         name = product.find_element(By.CSS_SELECTOR, "span.card-information__text").text
# #         price = product.find_element(By.CSS_SELECTOR, "span.price-item").text
# #         data.append([name, price])
# #         print(name, '-', price)
# # #CLICK FIRST PRODUCT
# #     # print(f'Found {len(products)} products')
# #     # first_product = products[0]
# #     # driver.execute_script("arguments[0].click();", first_product)
# #     # time.sleep(3)
# # # SCRAPE PRODUCT NAME
# # #     print("[4] Scraping product details...")
# # #     product_name = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'hi.product__title'))).text
# # #     product_price = driver.find_element(By.CSS_SELECTOR, 'span.price-item--regular').text
# # #
# # # # Description is usually inside <p> tags — yes, **p = paragraph**
# # #     product_description = driver.find_element(By.CSS_SELECTOR, 'div.product__description').text
# # #
# # #     print("\nPRODUCT SCRAPED:")
# # #     print("Product:", product_name)
# # #     print("Price:", product_price)
# # #     print("Description:", product_description[:200] + '...')
# #
# #     # STEP 5 — WRITE TO CSV
# #     print("[5] Saving to CSV...")
# #     with open(CSV_FILE, 'w', newline = '', encoding = 'utf-8') as f:
# #         writer = csv.writer(f)
# #         writer.writerow(['Name', 'Price', 'product-description'])
# #         writer.writerow(data)
# #     print("DONE — Data saved to", CSV_FILE)
# #
# # # ERROR HANDLING
# # except Exception as e:
# #     print("\nERROR OCCURRED")
# #     print(e)
# #     traceback.print_exc()
# #
# # # CLEANUP
# # finally:
# #     print("\nClosing browser...")
# #     driver.quit()
#
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

#CONFIGURATION
URL = 'https://powwow.store/collections/clothing/products/gb-nat00446-wolf-with-feather-headdress-3d-hoodie'

driver = webdriver.Chrome(service = Service(ChromeDriverManager().install()))
driver.get(URL)
time.sleep(3)
title = driver.find_element(By.CSS_SELECTOR, 'h1[itemprop="name"]').text
print(f'Product name, {title}')
driver.quit()