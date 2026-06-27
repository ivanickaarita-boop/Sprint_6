from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    top_order_button = (By.XPATH, ".//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']")
    bottom_order_button = (By.XPATH, ".//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']")
    scooter_logo = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")
    yandex_logo = (By.CLASS_NAME, "Header_LogoYandex__3TSOI")
    cookie_button = (By.ID, "rcc-confirm-button")

    def accept_cookies(self):
        buttons = self.driver.find_elements(*self.cookie_button)
        if buttons:
            buttons[0].click()

    def click_top_order_button(self):
        self.wait.until(EC.element_to_be_clickable(self.top_order_button)).click()

    def click_bottom_order_button(self):
        button = self.wait.until(EC.presence_of_element_located(self.bottom_order_button))
        self.driver.execute_script("arguments[0].scrollIntoView();", button)
        self.wait.until(EC.element_to_be_clickable(self.bottom_order_button)).click()

    def click_scooter_logo(self):
        self.wait.until(EC.element_to_be_clickable(self.scooter_logo)).click()

    def click_yandex_logo(self):
        self.wait.until(EC.element_to_be_clickable(self.yandex_logo)).click()

    def click_accordion_item(self, index):
        locator = (By.ID, f"accordion__heading-{index}")
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def get_accordion_text(self, index):
        locator = (By.ID, f"accordion__panel-{index}")
        return self.wait.until(EC.visibility_of_element_located(locator)).text