import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="class")
def driver():
    options = Options()
    options.add_argument("--remote-allow-origins=*")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    time.sleep(20)  # Ожидание 10 секунд перед закрытием
    driver.quit()


def test_open_website(driver):
    driver.get("https://ru.wikipedia.org/")
    print("Title:", driver.title)
    assert "Википедия" in driver.title

    wait = WebDriverWait(driver, 50)
    textarea = wait.until(EC.presence_of_element_located((By.ID, "searchInput")))
    textarea.send_keys("Казахстан" + Keys.ENTER)
    assert "Казахстан" in driver.title