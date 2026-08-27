from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class PaymentPage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # Navigation locators
    ACCOUNT_BUTTON = (By.ID, "navbarAccount")

    ORDERS_PAYMENT_MENU = (
        By.XPATH,
        "//button[contains(@aria-label,'Orders and Payment')]"
    )

    MY_PAYMENT_OPTIONS = (
        By.XPATH,
        "//button[contains(@aria-label,'saved payment methods')]"
    )

    # Add card section locators
    ADD_NEW_CARD_PANEL = (
        By.XPATH,
        "//mat-panel-title[contains(text(),'Add new card')]"
    )

    CARDHOLDER_NAME = (
        By.XPATH,
        "//mat-label[contains(text(),'Name')]/ancestor::mat-form-field//input"
    )

    CARD_NUMBER = (
        By.XPATH,
        "//mat-label[contains(text(),'Card Number')]/ancestor::mat-form-field//input"
    )

    EXPIRY_MONTH = (
        By.XPATH,
        "//mat-label[contains(text(),'Expiry Month')]/ancestor::mat-form-field//select"
    )

    EXPIRY_YEAR = (
        By.XPATH,
        "//mat-label[contains(text(),'Expiry Year')]/ancestor::mat-form-field//select"
    )

    SUBMIT_CARD = (By.ID, "submitButton")

    # Scroll item into view and click it.
    def wait_and_click(self, locator):
        el = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            el
        )
        el.click()

    # Scroll to field, wait until visible, clear it, and type text.
    def wait_and_type(self, locator, text):
        el = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            el
        )
        el.clear()
        el.send_keys(text)

    # Click Account → open Orders & Payments menu → open My Payment Options.
    def open_payment_options(self):
        self.wait_and_click(self.ACCOUNT_BUTTON)

        self.wait.until(
            EC.visibility_of_element_located(
                self.ORDERS_PAYMENT_MENU
            )
        )

        self.wait_and_click(self.ORDERS_PAYMENT_MENU)

        self.wait.until(
            EC.visibility_of_element_located(
                self.MY_PAYMENT_OPTIONS
            )
        )

        self.wait_and_click(self.MY_PAYMENT_OPTIONS)

    # Open Add New Card panel → enter name → enter card number
    # → select expiry month → select expiry year → click Submit.
    def add_new_card(self, name, number, month, year):
        self.wait_and_click(self.ADD_NEW_CARD_PANEL)

        self.wait_and_type(
            self.CARDHOLDER_NAME,
            name
        )

        self.wait_and_type(
            self.CARD_NUMBER,
            number
        )

        month_el = self.wait.until(
            EC.presence_of_element_located(
                self.EXPIRY_MONTH
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            month_el
        )

        Select(month_el).select_by_value(
            str(month)
        )

        year_el = self.wait.until(
            EC.presence_of_element_located(
                self.EXPIRY_YEAR
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            year_el
        )

        Select(year_el).select_by_value(
            str(year)
        )

        submit = self.wait.until(
            EC.element_to_be_clickable(
                self.SUBMIT_CARD
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            submit
        )

        submit.click()

    # Keep checking page HTML until last 4 digits appear.
    def wait_for_card_added(self, last4):
        self.wait.until(
            lambda d: last4 in d.page_source
        )

    # Return True if the last 4 digits are present in card list.
    def is_card_present_in_list(self, last4):
        return last4 in self.driver.page_source