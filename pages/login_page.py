from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

class LoginPage:
    # Navigation locators.
    ACCOUNT_BTN = (By.ID, "navbarAccount")
    ACCOUNT_LOGIN_BTN = (By.ID, "navbarLoginButton")
    
    # Login page locators.
    EMAIL = (By.ID, "email")
    PASSWORD = (By.ID, "password")
    REMEMBER_ME = (By.ID, "rememberMe-input")
    LOGIN_BTN = (By.ID, "loginButton")

    # Banners locators.
    WELCOME_DISMISS = (By.CSS_SELECTOR, "button[aria-label='Close Welcome Banner']")
    COOKIE_DISMISS = (By.CSS_SELECTOR, "a.cc-btn.cc-dismiss")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Wait until the element is clickable, then click it.
    def wait_and_click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()
    
    # Wait until the input field is ready, clear it, and type text.
    def wait_and_type(self, locator, text):
        elem = self.wait.until(EC.presence_of_element_located(locator))
        elem.clear()
        elem.send_keys(text)

    # Force-click the element using JavaScript when normal click fails.
    def js_click(self, locator):    
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].click();", element)

    # Dismiss welcome banner, cookie banner, snack-bar popups.
    def close_popups(self):
        try:
            self.wait_and_click(self.WELCOME_DISMISS)
        except:
            pass
        try:
            self.wait_and_click(self.COOKIE_DISMISS)
        except:
            pass
        try:
            self.driver.execute_script(
                "const el = document.querySelector('simple-snack-bar'); "
                "if (el && el.parentElement) { el.parentElement.style.display='none'; }"
                )
        except:
            pass

    # Navigate to base URL → close popups → open Account → open Login.
    def open_login_form(self, base_url):
        self.driver.get(base_url)
        self.close_popups()
        self.wait_and_click(self.ACCOUNT_BTN)
        self.wait_and_click(self.ACCOUNT_LOGIN_BTN)

    # Enter email → enter password → tick Remember Me → click Login.    
    def login(self, email, password):
        self.wait_and_type(self.EMAIL, email)
        self.wait_and_type(self.PASSWORD, password)
        self.js_click(self.REMEMBER_ME)
        self.js_click(self.LOGIN_BTN)