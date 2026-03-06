from selenium import webdriver
import threading
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains 
from time import sleep



def instance():
    options = webdriver.ChromeOptions()
    options.add_experimental_option(
            "prefs", {
                # block image loading
                "profile.managed_default_content_settings.images": 2,})
    options.add_argument('headless')

    driver = webdriver.Chrome(
            options=options
        )
    driver.get("https://web.uplearn.co.uk/login")

    wait = WebDriverWait(driver, timeout=4, poll_frequency=.2)

    email = driver.find_element(By.XPATH,'//*[@id="input-1"]')
    email.send_keys('username@email.com')   # Change Email
    password = driver.find_element(By.XPATH,'//*[@id="input-2"]')

    password.send_keys('password')  # Change Password
    password.send_keys(Keys.RETURN)

    wait.until(EC.presence_of_element_located((By.ID, "continue-button")))

    subject = driver.find_element(By.XPATH,'//*[@id="continue-button"]')
    subject.click()

    while True:
        driver.implicitly_wait(10)
        wait.until(EC.element_to_be_clickable((By.ID, "react-content")))
        # Intends to choose the first available paper but may have to be changed
        papers = driver.find_element(By.XPATH,'//*[@id="react-content"]/header/div[2]/div[2]/span[3]/div/a[2]')
        papers.click()

        driver.implicitly_wait(10)
        paper = driver.find_element(By.XPATH,'//*[@id="react-content"]/div/div[2]/div/div[1]/a')
        paper.click()

        driver.implicitly_wait(10)
        honour = driver.find_element(By.XPATH,'//*[@id="certify"]')
        honour.click()

        start = driver.find_element(By.XPATH,'//*[@id="page-top"]/div[2]/div[2]/div/div/div[2]/div/div/div/button')
        start.click()

        driver.implicitly_wait(10)
        finish = driver.find_element(By.XPATH,'//*[@id="submitExamAnswer"]')
        finish.click()

        save = driver.find_element(By.XPATH,'//*[@id="submitExamAnswerMarks"]')
        # 14 Exam questions should be changed specific to your paper
        for i in range(14):
                driver.implicitly_wait(10)
                sleep(0.8)
                wait.until(lambda driver: driver.find_element(By.XPATH,'//*[@id="submitExamAnswer"]'))
                save.click()
        driver.implicitly_wait(10)
        print(threading.active_count())
        
for i in range(60): # I ran 60 instances as that was what my pc could handle but should be changed lower or higher
    threading.Thread(target=instance).start()

         
