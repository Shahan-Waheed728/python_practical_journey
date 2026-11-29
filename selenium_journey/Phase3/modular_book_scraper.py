from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import StaleElementReferenceException
from selenium.common.exceptions import WebDriverException
import csv
import json
import logging
logging.basicConfig(
    level= logging.INFO,
    filename= "scraper.log",
    filemode= "a",
    encoding= "utf-8",
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

def extract_book_data(book):      
    title = book.find_element(By.CSS_SELECTOR,"h3 a").get_attribute("title") or ""
    price = book.find_element(By.CSS_SELECTOR,".product_price p").text.strip()
    availability = book.find_element(By.CSS_SELECTOR,"P.instock.availability").text.strip()
    book_data = {
        "title" : title,
        "price" : price,
        "availability" : availability
    }  
    return book_data
def validate_book_data(book_info):
    title = book_info["title"]
    price = book_info["price"]
    availability = book_info["availability"]
    if title.strip() and price.strip() and availability.strip():
        return True
    else:
        return False
def go_to_next_page(driver,wait):
    next_button = driver.find_elements(By.CSS_SELECTOR,".next a")
    if not next_button:
        return False
    previous_url = driver.current_url
    next_button[0].click()
    wait.until(EC.url_changes(previous_url))
    return True
def save_to_csv(all_books,filename):
    with open(filename,"w",newline = "",encoding = "utf-8-sig") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["title","price","availability"]
            )
        writer.writeheader()
        writer.writerows(all_books)
    logging.info(f"Exported {len(all_books)} books to {filename} successfully.")
def save_to_json(all_books,filename):
    with open(filename,"w",encoding= "utf-8") as file:
         json.dump(all_books,file,indent=4,ensure_ascii=False)
    logging.info(f"Exported {len(all_books)} books to {filename} successfully.")
all_books = []
valid_records = 0
invalid_records = 0
page_count = 0
driver = None
try:
    logging.info("Scraping job started.")
    driver = webdriver.Chrome()
    logging.info("Chrome browser initialized successfully.")
    driver.get("https://books.toscrape.com/catalogue/page-1.html")
    logging.info("Target website loaded successfully.")
    wait = WebDriverWait(driver,10)
    while True:
        books = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR,"article.product_pod"))
        )   
        for index in range(len(books)):
            for attempt in range(3):  
                logging.debug(f"Page {page_count+1}, Book {index+1}, Attempt {attempt+1}")               
                try:
                    books = driver.find_elements(
                        By.CSS_SELECTOR, "article.product_pod"
                        )    
                    book = books[index]
                    book_info = extract_book_data(book)
                    if validate_book_data(book_info):
                        valid_records += 1
                        all_books.append(book_info)
                    else:
                        logging.warning(f"Invalid: {book_info}")
                        invalid_records += 1
                    break
                except NoSuchElementException as e:
                    invalid_records += 1
                    logging.error(f"Specified element does not exists in web-page.{e}")
                    break
                except StaleElementReferenceException:
                    logging.warning(f"Page {page_count + 1}, Book {index +1}, Stale element on attempt {attempt +1 }.")                   
            else:
                logging.error(f"Book {index + 1} failed after 3 attempts.")
                invalid_records += 1
        save_to_csv(all_books,"csv_books.csv")
        save_to_json(all_books,"json_books.json")
        page_count +=1
        if page_count >= 3:
            logging.info("Scraping job done successfully.")
            break        
        if not go_to_next_page(driver,wait):
                break
    logging.info(f"Valid records: {valid_records}")
    logging.info(f"Invalid_records: {invalid_records}")
    logging.info(f"Length of all books: {len(all_books)}")

except TimeoutException as e:
    logging.error(f"Scraping timed out: {e}")
    if all_books:
        save_to_csv(all_books,"csv_books.csv")
        save_to_json(all_books,"json_books.json")
        logging.info("Collected records successfully recovered and saved..")
except WebDriverException as e:
    logging.critical(f"Web driver failure: {e}")
finally:
    if driver is not None:
        driver.quit()
        logging.info("Browser resources released successfully.")