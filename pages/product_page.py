from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage


class ProductPage(BasePage):
    CONTINUE_SHOPPING_LINK = (By.XPATH, "//*[@id='added-to-basket-modal-back-link']")  # Кнопка "Продолжить покупки"
    FIRST_PRODUCT_ADD_TO_CART_BUTTON = (By.XPATH, "/html/body/div[2]/div/div[3]/div[2]/section/figure[1]/div[2]/a")  # Первая кнопка "Добавить в корзину"
    FIRST_PRODUCT_PLUS_BUTTON = (By.XPATH, "/html/body/div[2]/div/div[3]/div[2]/section/figure[1]/div[2]/div[2]/span[2]")  # Кнопка "+"
    ADD_TO_CART_BUTTON = (By.XPATH, "/html/body/div[2]/div/div[3]/div[2]/section/figure[1]/div[2]/a")  # Кнопка "Добавить в корзину"
    GO_TO_CART_BUTTON = (By.XPATH, "/html/body/div[5]/label/div/a[1]")  # Кнопка "Перейти в корзину"

    def add_product_to_cart_once(self):
        # Нажимаем первую кнопку "Добавить в корзину"
        self.click(self.FIRST_PRODUCT_ADD_TO_CART_BUTTON)
        # Ждём появления окна с предложением продолжить покупки
        WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.CONTINUE_SHOPPING_LINK)).click()
    def add_product_to_cart_twice(self):
        # Выбираем первый товар в списке
        plus_button = self.driver.find_element(*self.FIRST_PRODUCT_PLUS_BUTTON)
        plus_button.click()  # Нажимаем на "+", увеличивая количество до 2

        # Нажимаем на кнопку "Добавить в корзину"
        add_to_cart_button = self.driver.find_element(*self.ADD_TO_CART_BUTTON)
        add_to_cart_button.click()

        # Появляется окно об успешном добавлении в корзину,ждём появления кнопки "Перейти в корзину" и нажимаем её
        go_to_cart_button = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.GO_TO_CART_BUTTON))
        go_to_cart_button.click()
