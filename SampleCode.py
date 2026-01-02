from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager

# Launch Chrome browser
driver = webdriver.Chrome()

# Open Google
driver.get("https://www.google.com")

# Find the search box and type text
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Selenium with Python")
search_box.send_keys(Keys.RETURN)

# Print the page title
print("Page title is:", driver.title)

# Close the browser
driver.quit()
