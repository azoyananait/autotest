from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def scroll_to_element(self, locator):
        """Прокручивает элемент в область видимости перед кликом"""
        element = WebDriverWait(self.driver, 30).until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)

    def click(self, locator):
        """Метод для клика по элементу с предварительной прокруткой"""
        self.scroll_to_element(locator)
        self.scroll_to_element(locator)
        WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(locator)).click()


    def fill_field(self, locator, value):
        """Заполняет поле формы указанным значением"""
        element = WebDriverWait(self.driver, 30).until(EC.presence_of_element_located(locator))
        element.clear()  # Очищаем поле
        element.send_keys(value)  # Вводим значение

    def remove_overlay(self, selector):
        overlay = self.driver.find_element(selector[0], selector[1])
        self.driver.execute_script("arguments[0].remove();", overlay)