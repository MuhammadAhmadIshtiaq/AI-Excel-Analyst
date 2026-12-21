import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
BASE_URL = os.environ.get("BASE_URL", "http://192.168.49.2:30081")
options = Options()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
driver = webdriver.Remote(command_executor="http://localhost:4444/wd/hub", options=options)
try:
    driver.get(BASE_URL + "/docs")
    WebDriverWait(driver, 15).until(EC.title_contains("AI Data Analyst API"))
    print(f"PASS: docs page title is '{driver.title}'")
    driver.get(BASE_URL + "/api/health")
    assert "ok" in driver.page_source
    print("PASS: health endpoint ok")
    driver.get(BASE_URL + "/metrics")
    assert "ai_excel_up" in driver.page_source
    print("PASS: metrics endpoint up")
    print("Selenium tests: 3 passed")
finally:
    driver.quit()
