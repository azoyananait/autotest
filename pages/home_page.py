from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.expected_conditions import visibility_of_element_located  # Добавляем импорт
from time import sleep

from pages.base_page import BasePage


class HomePage(BasePage):
    CATALOG_MENU = (By.XPATH, "//a[@href='/catalog/']")
    VENTILATION_SUBMENU = (By.XPATH, "//a[@href='/catalog/ventilyatsiya/']")
    LEFT_SIDEBAR_MENU = (By.XPATH, "//div[@class='aside']")  # Добавляем селектор для левого меню
    WATER_HEATERS_CATEGORY = (By.XPATH, "/html/body/div[2]/div/div[3]/div[3]/ul/li[4]/span")  # Актуальный Xpath для "Водонагреватели"

    def open(self, url):
        self.driver.get(url)

    def navigate_to_ventilation(self):
        # Ждём, пока страница полностью загрузится (уменьшаем ожидание до минимума)
        WebDriverWait(self.driver, 5).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        # Находим элемент "Каталог"
        catalog_menu = self.driver.find_element(*self.CATALOG_MENU)
        # Наводим курсор на элемент "Каталог"
        ActionChains(self.driver).move_to_element(catalog_menu).perform()
        # Кликаем на подменю "Вентиляция"
        vent_submenu = self.driver.find_element(*self.VENTILATION_SUBMENU)
        vent_submenu.click()

    def hover_side_menu_and_select_category(self, category_name):
        # Прокручиваем страницу вверх
        self.driver.execute_script("window.scrollTo(0, 0);")
        sleep(1)

        # Уменьшили ожидание появления меню
        left_sidebar_menu = WebDriverWait(self.driver, 5).until(visibility_of_element_located(self.LEFT_SIDEBAR_MENU))

        # Наводим курсор на элемент бокового меню
        ActionChains(self.driver).move_to_element(left_sidebar_menu).perform()

        # Находим ссылку "Водонагреватели"
        water_heaters_link = self.driver.find_element(*self.WATER_HEATERS_CATEGORY)

        # Выполняем клик на ссылку
        water_heaters_link.click()

        # ожидание появления элемента после перехода
        category_element = (By.XPATH, "//div[contains(text(),'Водонагреватели')]")
