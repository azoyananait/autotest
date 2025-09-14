from selenium.webdriver.common.by import By
from .base_page import BasePage
import random
import string


class CheckoutPage(BasePage):
    ORDER_FORM_PHONE = (By.XPATH, "/html/body/div[2]/div/div[3]/section/form/div[1]/div[2]/ul[1]/li[1]/div/input")
    ORDER_FORM_EMAIL = (By.XPATH, "/html/body/div[2]/div/div[3]/section/form/div[1]/div[2]/ul[1]/li[2]/div/input")
    ORDER_FORM_FULLNAME = (By.XPATH, "/html/body/div[2]/div/div[3]/section/form/div[1]/div[2]/ul[1]/li[3]/div/input")
    PAYMENT_METHOD_CASH_ON_DELIVERY = (By.XPATH, "/html/body/div[2]/div/div[3]/section/form/div[1]/div[2]/ul[2]/li[1]/label/input")
    PLACE_ORDER_BUTTON = ((By.XPATH, "/html/body/div[2]/div/div[3]/section/form/div[2]/input[1]"))


    def place_order(self):
        # Генерируем случайные данные
        phone_number = ''.join(random.choice(string.digits) for _ in range(10))
        email_address = f"{''.join(random.choices(string.ascii_lowercase, k=8))}@example.com"
        full_name = f"{''.join(random.choices(string.ascii_uppercase, k=10))}"

        # Заполняем поля формы
        self.fill_field(self.ORDER_FORM_PHONE, phone_number)
        self.fill_field(self.ORDER_FORM_EMAIL, email_address)
        self.fill_field(self.ORDER_FORM_FULLNAME, full_name)

        # Выбираем оплату наличными при получении
        self.click(self.PAYMENT_METHOD_CASH_ON_DELIVERY)

