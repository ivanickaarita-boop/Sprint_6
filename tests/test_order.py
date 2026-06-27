import allure
import pytest

from data.order_data import ORDER_DATA
from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.order_success_page import OrderSuccessPage


@allure.feature("Заказ самоката")
class TestOrder:
    @pytest.mark.parametrize("order_data", ORDER_DATA)
    def test_order_should_be_created(self, driver, order_data):
        main_page = MainPage(driver)
        main_page.accept_cookies()

        if order_data["use_top_button"]:
            main_page.click_top_order_button()
        else:
            main_page.click_bottom_order_button()

        order_page = OrderPage(driver)
        order_page.fill_first_order_page(
            order_data["name"],
            order_data["surname"],
            order_data["address"],
            order_data["metro"],
            order_data["phone"],
        )
        order_page.fill_second_order_page(
            order_data["date"],
            order_data["rental_period"],
            order_data["colour"],
            order_data["comment"],
        )

        success_page = OrderSuccessPage(driver)

        assert success_page.is_order_created()