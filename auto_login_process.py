from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Get user input
username = input("Enter your username: ")
password = input("Enter your password: ")

# Start driver
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

# Open the login page
driver.get("https://the-internet.herokuapp.com/login")

# Wait for username field
username_field = wait.until(
    EC.presence_of_element_located((By.ID, "username"))
)
username_field.send_keys(username)

# Wait for password field
password_field = wait.until(
    EC.presence_of_element_located((By.ID, "password"))
)
password_field.send_keys(password)

# Click login button
login_button = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
)
login_button.click()

time.sleep(5)
driver.quit()
# tomsmith
# SuperSecretPassword!
