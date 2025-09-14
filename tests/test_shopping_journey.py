import pytest
from pages.home_page import HomePage
from pages.catalog_page import CatalogPage
from pages.second_product import SecondProductPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from selenium.webdriver.common.by import By

@pytest.mark.usefixtures("browser")
class TestComplexPurchase:
    def test_complex_purchase(self, browser):
        home_page = HomePage(browser)
        catalog_page = CatalogPage(browser)
        product_page = ProductPage(browser)
        cart_page = CartPage(browser)
        checkout_page = CheckoutPage(browser)
        second_product = SecondProductPage(browser)

        # 1. Переход на страницу "Вентиляция"
        home_page.open("https://santehopt-perm.ru")
        home_page.navigate_to_ventilation()

        # 2. Применение фильтров и пропуск оформления заказа
        catalog_page.apply_filters()

        # 3. Выбираем первый товар и добавляем в корзину
        product_page.add_product_to_cart_once()

        # 4. Появляется всплывающее окно после добавления товара в корзину
        continue_shopping_link = (By.XPATH, "//*[@id='added-to-basket-modal-back-link']")

        # 5. Возвращаемся к боковому меню и выбираем категорию "Водонагреватели"
        home_page.hover_side_menu_and_select_category("Водонагреватели")

        # 6. Применяем фильтры для водонагревателей (иногда нестабильно!)
        second_product.apply_second_product_filters()

        # 7. Выбираем первый товар и добавляем в корзину дважды
        product_page.add_product_to_cart_twice()

        # 8. Переход к оформлению заказа
        cart_page.proceed_to_checkout()

        # 9. Оформляем заказ
        checkout_page.place_order()

