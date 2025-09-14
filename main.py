# pocket/main.py

import requests
import pandas as pd

from helpers.selenium_usage import get_driver

df = pd.read_csv('data/part_000000.csv')

url_list = df['url'].tolist()
for index, url in enumerate(url_list):
    try:
        page = requests.get(url)
        with open(f'results/page{index}.html', 'w') as f:
            f.write(page.text)
    except:
        continue
