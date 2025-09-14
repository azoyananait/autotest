from selenium.webdriver.common.by import By
from .base_page import BasePage


class CatalogPage(BasePage):
    # Константы для меток и значений фильтров
    HEIGHT_LABEL = "Высота"
    COUNTRY_LABEL = "Страна"
    HEIGHT_VALUE = "181 мм"
    COUNTRY_VALUE = "Россия"

    # Селекторы элементов
    HEIGHT_FILTER = (By.XPATH, "/html/body/div[2]/div/div[3]/div[2]/div[2]/form/div/span[2]/div")  # Блок фильтра высоты
    HEIGHT_OPTION = (By.XPATH, "//a[normalize-space()='181 мм']")  # Опция высоты
    COUNTRY_FILTER = (By.XPATH, "/html/body/div[2]/div/div[3]/div[2]/div[2]/form/div/span[6]/div/div")  # Блок фильтра страны
    COUNTRY_OPTION_RUSSIA = (By.XPATH, "//a[normalize-space()='Россия']")  # Опция страны Россия
    SUBMIT_BUTTON = (By.XPATH, "//*[@id='set_filter']")  # Новая кнопка применения фильтров

    # Метод для применения фильтров
    def apply_filters(self):
        self.click(self.HEIGHT_FILTER)
        self.click(self.HEIGHT_OPTION)
        self.click(self.COUNTRY_FILTER)
        self.click(self.COUNTRY_OPTION_RUSSIA)
        self.click(self.SUBMIT_BUTTON)