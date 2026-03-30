
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
def run_automation():
    # Initialize the Chrome driver
    driver = webdriver.Chrome()
    try:
        # 1. Visit the URL
        driver.get("https://www.saucedemo.com/")
        driver.maximize_window()

        # 2. Login
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        # Give it a moment to load
        time.sleep(2)

        # 3. Fetch Title and URL
        page_title = driver.title
        current_url = driver.current_url

        print(f"Title: {page_title}")
        print(f"URL: {current_url}")

        # 4. Extract entire contents and save to file
        page_content = driver.page_source
        with open("Webpage_task_10.txt", "w", encoding="utf-8") as file:
            file.write(page_content)
        print("Page content saved to Webpage_task_10.txt")
    finally:
        driver.quit()
if __name__ == "__main__":
    run_automation()