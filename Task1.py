'''
Expected Outcome
- The browser launches and opens the ShoppersStack website
- The **APPLE** category page is displayed
- The pincode  is entered successfully
- The **Check** button is clicked after becoming clickable
- Delivery check process is triggered
- Script executes smoothly without errors
'''
from time import sleep

#imported all the necessary functions
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import visibility_of_element_located
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC #EC is alias name

#created a object of chrome options
options = ChromeOptions()

#added experimental options so that it will hold on the screen
options.add_experimental_option('detach', True)

#created an object driver which holds the chrome broswer
driver = Chrome(options=options)

#1. Launching the browser in maximized window
driver.get('https://www.shoppersstack.com/')
driver.maximize_window()
sleep(30)
#assigned actions for performing actions and wait for implementing explicit wait
actions = ActionChains(driver)
wait = WebDriverWait(driver, 30)

#2. Pointed to the apple element and scrolled to it
apple = driver.find_element(By.XPATH, '(//div[@class="featuredProducts_cardContainer__r2Ou6"]//div)[1]')
actions.scroll_to_element(apple).perform()
apple.click()


#3. The pincode is find and entered in field
pincode = wait.until(EC.visibility_of_element_located(
    (By.XPATH, '//input[@name="Check Delivery"]')
))
pincode.send_keys('302021')

#4. Check button is located and clicked
sleep(2)
check = wait.until(EC.visibility_of_element_located(
    (By.XPATH, '//button[@name="Check"]')
))
check.click()

#5. Driver closed
driver.quit()

