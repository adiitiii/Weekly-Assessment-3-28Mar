'''
### Expected Outcome
- The browser launches and opens Myntra website
- Hovering over **Genz** displays the subcategory
- **Jackets Under ₹899** is clicked successfully
- 2 filter checkbox is selected
- Products are sorted according to the chosen option
- The specified product is clicked and displayed
- The product is added to bag
- Script executes smoothly without errors
'''
from time import sleep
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

#block unnecessary pop ups
options.add_argument("--disable-notifications")

#created an object driver which holds the chrome broswer
driver = Chrome(options=options)

#1. Launching the browser in maximized window
driver.get('https://www.myntra.com/')

#2. Maximized the broswer window
driver.maximize_window()

#creates an object for action chain using driver
actions = ActionChains(driver)

#3. Hovered over genz section
genz = driver.find_element(By.XPATH, '(//a[text()="Genz"])[1]')
actions.move_to_element(genz).perform()
sleep(2)

#4. clicked on jackets under 899
driver.find_element(By.XPATH, '//li[@data-reactid="836"]').click()
sleep(3)

#5. Select any 2 filter under the product filters (e.g., brand, size, or color)
driver.find_element(By.XPATH, '(//label[@class="common-customCheckbox vertical-filters-label"])[2]').click()
driver.find_element(By.XPATH, '(//label[@class="common-customCheckbox vertical-filters-label"])[3]').click()

#6.  Click on the **Sort By** 'Popularity'
driver.find_element(By.XPATH, '//div[@class="sort-sortBy"]').click()
sleep(3)
driver.find_element(By.XPATH, '//ul[@class="sort-list"]//li[3]').click() #popularity

#7. Click on the any one product
driver.find_element(By.XPATH, '//ul[@class="results-base"]//li[1]').click()

# switching to the new window handle
driver.switch_to.window(driver.window_handles[1])
sleep(3)

#8. Select size
driver.find_element(By.XPATH, '(//p[@class="size-buttons-unified-size"])[3]').click()
sleep(3)

#9. Add to bag
driver.find_element(By.XPATH, '//span[@class="myntraweb-sprite pdp-whiteBag sprites-whiteBag pdp-flex pdp-center"]').click()

# quitting browser
driver.quit()