from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from time import sleep
from selenium.webdriver.firefox.options import Options
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
from fake_useragent import UserAgent

def get_url(i: int, list_: list):
    url = list_[i]
    return url


def get_driver(i: int, urls: list):
    url = get_url(i,urls)
    options = Options()
    options.add_argument('--headless')
    ua = UserAgent()
    user_agent = ua.random
    options.add_argument(f'user-agent:{user_agent}')
    driver = webdriver.Chrome(
        service=Service('/Users/chromedriver'),
        options=options)
    driver.get(url)
    sleep(2)
    driver.maximize_window()
    # driver.save_screenshot("homepage.png")
    browser = driver
    html = browser.page_source
    # soup = BeautifulSoup(browser.page_source, 'html.parser')
    driver.close()
    return html

