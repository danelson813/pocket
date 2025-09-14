import bs4
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from time import sleep
from selenium.webdriver.firefox.options import Options
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
from fake_useragent import UserAgent
import pandas as pd
from bs4 import BeautifulSoup

df = pd.read_csv('data/part_000000.csv')
url_list = df['url'].tolist()



def get_url(url_list_: list, i_: int) -> str:
    return url_list_[i_]


def get_driver(url_list_: list) -> bs4.BeautifulSoup:
    url = get_url(url_list, i)
    print(url)
    options = Options()
    options.add_argument('--headless')
    ua = UserAgent()
    user_agent = ua.random
    options.add_argument(f'user-agent:{user_agent}')
    driver = webdriver.Firefox(
        service=Service('/Users/geckodriver'),
        options=options)
    driver.get(url)
    sleep(10)
    driver.maximize_window()
    # driver.save_screenshot("homepage.png")
    browser = driver
    html = browser.page_source
    soup_ = BeautifulSoup(html, 'html.parser')
    driver.close()

    return soup_


if __name__ == '__main__':
    for i in range(1,1001):
        try:
            soup = get_driver(url_list)
            title = soup.find('title').text
            with open(f'data/{title}.html', 'w') as f:
                f.write(str(soup))
        except:
            continue
