from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class OrderSuccessPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    success_modal = (By.XPATH, ".//div[contains(text(), 'Заказ оформлен')]")

    def is_order_created(self):
        return self.wait.until(EC.visibility_of_element_located(self.success_modal)).is_displayed()