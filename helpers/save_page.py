from selenium import webdriver

driver = webdriver.Chrome(executable_path=r"C:\Program Files (x86)\Selenium\chromedriver.exe")

driver.get("http://www.example.com")
with open('page.html', 'w') as f:
    f.write(driver.page_source)