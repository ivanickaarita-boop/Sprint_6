import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OrderSuccessPage(BasePage):
    success_modal = (By.XPATH, ".//div[contains(text(), 'Заказ оформлен')]")

    @allure.step("Проверить, что заказ создан")
    def is_order_created(self):
        return self.is_element_displayed(self.success_modal)