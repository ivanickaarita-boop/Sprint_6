import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Кликнуть по элементу")
    def click_element(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    @allure.step("Ввести текст в поле")
    def set_text(self, locator, text):
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(text)

    @allure.step("Получить текст элемента")
    def get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    @allure.step("Проверить, что элемент отображается")
    def is_element_displayed(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()

    @allure.step("Проскроллить к элементу")
    def scroll_to_element(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Получить список элементов")
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("Переключиться на новую вкладку")
    def switch_to_new_window(self, old_tabs_count):
        self.wait.until(lambda driver: len(driver.window_handles) == old_tabs_count + 1)
        self.driver.switch_to.window(self.driver.window_handles[-1])

    @allure.step("Получить количество вкладок")
    def get_windows_count(self):
        return len(self.driver.window_handles)

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Получить заголовок страницы")
    def get_title(self):
        return self.driver.title

    @allure.step("Дождаться загрузки новой вкладки")
    def wait_for_not_blank_page(self):
        self.wait.until(lambda driver: driver.current_url != "about:blank")