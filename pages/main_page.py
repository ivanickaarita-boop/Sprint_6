import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class MainPage(BasePage):
    top_order_button = (By.XPATH, ".//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']")
    bottom_order_button = (By.XPATH, ".//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']")
    scooter_logo = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")
    yandex_logo = (By.CLASS_NAME, "Header_LogoYandex__3TSOI")
    cookie_button = (By.ID, "rcc-confirm-button")

    @allure.step("Принять cookies")
    def accept_cookies(self):
        buttons = self.find_elements(self.cookie_button)
        if buttons:
            buttons[0].click()

    @allure.step("Кликнуть верхнюю кнопку Заказать")
    def click_top_order_button(self):
        self.click_element(self.top_order_button)

    @allure.step("Кликнуть нижнюю кнопку Заказать")
    def click_bottom_order_button(self):
        self.scroll_to_element(self.bottom_order_button)
        self.click_element(self.bottom_order_button)

    @allure.step("Кликнуть логотип Самоката")
    def click_scooter_logo(self):
        self.click_element(self.scooter_logo)

    @allure.step("Кликнуть логотип Яндекса")
    def click_yandex_logo(self):
        self.click_element(self.yandex_logo)

    @allure.step("Кликнуть вопрос в аккордеоне")
    def click_accordion_item(self, index):
        locator = (By.ID, f"accordion__heading-{index}")
        self.scroll_to_element(locator)
        self.click_element(locator)

    @allure.step("Получить текст ответа в аккордеоне")
    def get_accordion_text(self, index):
        locator = (By.ID, f"accordion__panel-{index}")
        return self.get_text(locator)

    @allure.step("Перейти на Дзен через логотип Яндекса")
    def open_yandex_logo_in_new_window(self):
        old_tabs_count = self.get_windows_count()
        self.click_yandex_logo()
        self.switch_to_new_window(old_tabs_count)
        self.wait_for_not_blank_page()

    @allure.step("Проверить, что открылась страница Дзена")
    def is_dzen_page_opened(self):
        current_url = self.get_current_url().lower()
        title = self.get_title().lower()

        return "dzen.ru" in current_url or "ya.ru" in current_url or "дзен" in title or "dzen" in title