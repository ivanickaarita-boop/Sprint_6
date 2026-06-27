import allure
from selenium.webdriver.support.ui import WebDriverWait

from conftest import BASE_URL
from pages.main_page import MainPage


@allure.feature("Логотипы")
class TestLogo:
    def test_scooter_logo_opens_main_page(self, driver):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.click_top_order_button()
        main_page.click_scooter_logo()

        assert driver.current_url == BASE_URL

    def test_yandex_logo_opens_dzen_in_new_window(self, driver):
        main_page = MainPage(driver)
        main_page.accept_cookies()

        old_tabs_count = len(driver.window_handles)
        main_page.click_yandex_logo()

        wait = WebDriverWait(driver, 15)
        wait.until(lambda driver: len(driver.window_handles) == old_tabs_count + 1)

        driver.switch_to.window(driver.window_handles[1])
        wait.until(lambda driver: driver.current_url != "about:blank")

        current_url = driver.current_url.lower()
        title = driver.title.lower()

        assert "dzen.ru" in current_url or "ya.ru" in current_url or "дзен" in title or "dzen" in title