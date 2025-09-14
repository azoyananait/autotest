from selenium.webdriver.common.by import By
from .base_page import BasePage


class SecondProductPage(BasePage):
    INSTALL_TYPE_LABEL = "Тип установки"
    INSTALL_TYPE_VALUE = "Подвесной"
    COLOR_LABEL = "Цвет"
    COLOR_VALUE = "Белый"

    # Селекторы элементов
    INSTALL_TYPE_FILTER = (By.XPATH, "/html/body/div[2]/div/div[3]/div[2]/div[2]/form/div/span[4]/div/div")  # Блок фильтра "Тип установки"
    INSTALL_TYPE_OPTION = (By.XPATH, f"//a[normalize-space()='{INSTALL_TYPE_VALUE}']")  # Опция "Подвесной"
    COLOR_FILTER = (By.XPATH, "/html/body/div[2]/div/div[3]/div[2]/div[2]/form/div/span[14]/div/div")  # Блок фильтра "Цвет"
    COLOR_OPTION = (By.XPATH, f"//a[normalize-space()='{COLOR_VALUE}']")  # Опция "Белый"
    SUBMIT_BUTTON = (By.XPATH, "//*[@id='set_filter']")  # Кнопка "Подобрать"

    # Метод для применения фильтров
    def apply_second_product_filters(self):
        # Открываем фильтр "Тип установки"
        self.click(self.INSTALL_TYPE_FILTER)
        # Выбираем вариант "Подвесной"
        self.click(self.INSTALL_TYPE_OPTION)

        # Открываем фильтр "Цвет"
        self.click(self.COLOR_FILTER)
        # Выбираем вариант "Белый"
        self.click(self.COLOR_OPTION)

        # Нажимаем кнопку "Подобрать"
        self.click(self.SUBMIT_BUTTON)
