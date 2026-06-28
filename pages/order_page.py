import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage


class OrderPage(BasePage):
    name_input = (By.XPATH, ".//input[@placeholder='* Имя']")
    surname_input = (By.XPATH, ".//input[@placeholder='* Фамилия']")
    address_input = (By.XPATH, ".//input[@placeholder='* Адрес: куда привезти заказ']")
    metro_input = (By.XPATH, ".//input[@placeholder='* Станция метро']")
    phone_input = (By.XPATH, ".//input[@placeholder='* Телефон: на него позвонит курьер']")
    next_button = (By.XPATH, ".//button[text()='Далее']")

    date_input = (By.XPATH, ".//input[@placeholder='* Когда привезти самокат']")
    rental_period_dropdown = (By.CLASS_NAME, "Dropdown-placeholder")
    comment_input = (By.XPATH, ".//input[@placeholder='Комментарий для курьера']")
    order_button = (By.XPATH, ".//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']")
    confirm_order_button = (By.XPATH, ".//button[text()='Да']")

    @allure.step("Заполнить первую страницу заказа")
    def fill_first_order_page(self, name, surname, address, metro, phone):
        self.set_text(self.name_input, name)
        self.set_text(self.surname_input, surname)
        self.set_text(self.address_input, address)
        self.set_text(self.metro_input, metro)

        metro_option = (By.XPATH, f".//div[text()='{metro}']")
        self.click_element(metro_option)

        self.set_text(self.phone_input, phone)
        self.click_element(self.next_button)

    @allure.step("Заполнить вторую страницу заказа")
    def fill_second_order_page(self, date, rental_period, colour, comment):
        self.set_text(self.date_input, date)
        self.set_text(self.date_input, Keys.ENTER)

        self.click_element(self.rental_period_dropdown)
        rental_option = (By.XPATH, f".//div[text()='{rental_period}']")
        self.click_element(rental_option)

        colour_checkbox = (By.XPATH, f".//label[text()='{colour}']")
        self.click_element(colour_checkbox)

        self.set_text(self.comment_input, comment)
        self.click_element(self.order_button)
        self.click_element(self.confirm_order_button)