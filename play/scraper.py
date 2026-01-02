from selenium import webdriver
from selenium.webdriver.common.by import By
website='https://www.selenium.dev/documentation/webdriver/getting_started'
path='Windows\chromedriver'
def scrape(name):
    driver=webdriver.Chrome()
    driver.get(website)
    return 'strhhh'+name
    