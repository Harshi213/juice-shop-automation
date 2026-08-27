import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config.config_loader import get_base_url, get_credentials
from utils.card_generator import generate_unique_card
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def driver():
    opts = Options()
    opts.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=opts)

    yield driver
    driver.quit()


@pytest.fixture(scope="session", autouse=True)
def login_once(driver):
    base_url = get_base_url()
    creds = get_credentials()

    login_page = LoginPage(driver)
    login_page.open_login_form(base_url)
    login_page.login(creds["email"], creds["password"])

    time.sleep(1)
    yield


@pytest.fixture
def unique_card():
    return generate_unique_card()


@pytest.fixture
def base_url():
    return get_base_url()