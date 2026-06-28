import allure
import pytest

from data.faq_data import FAQ_DATA
from pages.main_page import MainPage


@allure.feature("Вопросы о важном")
class TestAccordion:
    @allure.title("Проверка текста ответа в разделе Вопросы о важном")
    @pytest.mark.parametrize("index, expected_text", FAQ_DATA)
    def test_accordion_item_shows_correct_text(self, driver, index, expected_text):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.click_accordion_item(index)

        assert main_page.get_accordion_text(index) == expected_text