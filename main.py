from lxml import html
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import random
import time
import to_excel

chrome_options = Options()
chrome_options.add_argument("--headless")
driver = webdriver.Chrome(options=chrome_options)

url = "https://www.google.com/search?q=israel&newwindow=1&sca_esv=ffa6a5b912f672b6&biw=1536&bih=742&prmd=nivsbz&sxsrf=ACQVn09wQ8_iCoJ5EADeXNIrutkCtRFpnw%3A1713812340239&source=lnt&tbs=cdr%3A1%2Ccd_min%3A1%2F1%2F2023%2Ccd_max%3A4%2F3%2F2024&tbm=nws"


driver.get(url)
curr_page = 1
random_wait = random.randint(0, 15)
info = []
while True:
    driver.implicitly_wait(random_wait)
    page_source = driver.page_source
    tree = html.fromstring(page_source)
    articles = tree.xpath("//div[contains(@class, 'SoaBEf')]")
    print(f"Total articles found on page {curr_page}: ", len(articles))

    total_article = len(articles)
    current_article_count = 1


    for article in articles:
        print(f"Getting article ", current_article_count, "of ", total_article)
        heading = article.xpath(".//div[contains(@role, 'heading')]/text()")[0]
        article_url = article.xpath(".//div/a/@href")[0]
        article_info = {
            "article" : article_url,
            "heading" : heading
        }
        info.append(article_info)
        if current_article_count < total_article:
            current_article_count += 1
        else:
            print("All articles on this page scrapped")
        # time.sleep(1)

    try:
        next_button = tree.xpath("//a[contains(@id, 'pnnext')]/@href")[0]
        next_page_url = "https://www.google.com" + next_button
        # print(next_page_url)
        driver.get(next_page_url)
    except Exception as e:
        print(f"Got exception while going through pages: {e}")
        break
    curr_page += 1
to_excel.save_to_excel(info)

