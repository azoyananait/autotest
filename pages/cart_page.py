from selenium.webdriver.common.by import By
from .base_page import BasePage


class CartPage(BasePage):
    CHECKOUT_BUTTON = (By.XPATH, "//*[@id='btn-basket-next-step-to-order']")  # Кнопка "Оформить заказ"

    def proceed_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)