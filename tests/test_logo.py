import allure

from data.urls import BASE_URL
from pages.main_page import MainPage


@allure.feature("Логотипы")
class TestLogo:
    @allure.title("Проверка перехода на главную страницу по логотипу Самоката")
    def test_scooter_logo_opens_main_page(self, driver):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.click_top_order_button()
        main_page.click_scooter_logo()

        assert main_page.get_current_url() == BASE_URL

    @allure.title("Проверка открытия Дзена по логотипу Яндекса")
    def test_yandex_logo_opens_dzen_in_new_window(self, driver):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.open_yandex_logo_in_new_window()

        assert main_page.is_dzen_page_opened()