#Milla Karjalainen 8.2.2026 UI-testing // Selenium

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Edge()

try:
    driver.get("https://www.eventgarden.fi/") #Mitä sivua testataan
    time.sleep(3)
    driver.save_screenshot("page_etusivu.png")

    try: #Etsitään cookiet ja hyväksytään ne, vaikka todettiin että tämä toimii myös ilman hyväksymistä?
        cookie_button = driver.find_element(By.XPATH, "//button[contains(text(),'Hyväksy')]")
        cookie_button.click()
        print("Cookie hyväksytty")
        time.sleep(2)
    except:
        print("Cookie-banneria ei löytynyt")

    driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);") #Scrollataan etusivulla ja otetaan screenshot etusivusta, kun scrollattu
    time.sleep(2)
    driver.save_screenshot("page_etusivu_scrolled.png")

    try:
        first_link = driver.find_element(By.XPATH, "//a[contains(@href, '#palvelumme')]")  #Klikataan linkkiä etusivulla josta päästään näkemään palvelut
        first_link.click()
        time.sleep(3)
        driver.save_screenshot("page_#palvelumme.png")
    except:
        print("Linkkiä ei löydy")

    try:
        contact_link = driver.find_element(By.XPATH, "//a[contains(@href, 'https://www.eventgarden.fi/tarjouspyynto/')]") #Jatketaan tarjouspyyntö sivulle
        contact_link.click()
        time.sleep(3)
        driver.save_screenshot("page_tarjouspyynto.png")
    except:
        print("Linkkiä ei löytynyt")

    try:
        cookie_button = driver.find_element(By.XPATH, "//a[contains(@href, 'https://www.eventgarden.fi/yhteys/')]") #Siirrytään yhteydenotto-sivulle + screenshot
        cookie_button.click()
        time.sleep(3)
        driver.save_screenshot("page_yhteydenotto.png")
    except:
        print("Linkkiä ei löytynyt")

    driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);") #Scrollataan sivuston keskivaiheille ja otetaan viimeinen screenshot
    time.sleep(2)
    driver.save_screenshot("page_yhteydenotto_scrolled.png")

finally:
    driver.quit() #Sammutetaan selain oikein
    
