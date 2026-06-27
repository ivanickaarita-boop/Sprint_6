from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class OrderPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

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

    def fill_first_order_page(self, name, surname, address, metro, phone):
        self.wait.until(EC.visibility_of_element_located(self.name_input)).send_keys(name)
        self.driver.find_element(*self.surname_input).send_keys(surname)
        self.driver.find_element(*self.address_input).send_keys(address)
        self.driver.find_element(*self.metro_input).send_keys(metro)

        metro_option = (By.XPATH, f".//div[text()='{metro}']")
        self.wait.until(EC.element_to_be_clickable(metro_option)).click()

        self.driver.find_element(*self.phone_input).send_keys(phone)
        self.driver.find_element(*self.next_button).click()

    def fill_second_order_page(self, date, rental_period, colour, comment):
        self.wait.until(EC.visibility_of_element_located(self.date_input)).send_keys(date)
        self.driver.find_element(*self.date_input).send_keys(Keys.ENTER)

        self.driver.find_element(*self.rental_period_dropdown).click()
        rental_option = (By.XPATH, f".//div[text()='{rental_period}']")
        self.wait.until(EC.element_to_be_clickable(rental_option)).click()

        colour_checkbox = (By.XPATH, f".//label[text()='{colour}']")
        self.wait.until(EC.element_to_be_clickable(colour_checkbox)).click()

        self.driver.find_element(*self.comment_input).send_keys(comment)
        self.driver.find_element(*self.order_button).click()
        self.wait.until(EC.element_to_be_clickable(self.confirm_order_button)).click()