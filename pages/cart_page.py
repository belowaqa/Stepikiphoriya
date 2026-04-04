from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from base.base import Base

class CartPage(Base):
    url = "https://iphoriya.ru/cart"

    # locators
    ITEM_NAME_CHECK = "//div[contains(@class, 'product-name')]//a"
    ITEM_PRICE_CHECK = "//span[@class='woocommerce-Price-amount amount']"
    PLACE_ORDER_BUTTON = "//div[@class='cart-collaterals']//a[contains(., 'Оформить заказ')]"

    # getters
    def get_item_name(self):
        return WebDriverWait(self.driver, timeout=10).until(
            EC.element_to_be_clickable((By.XPATH, self.ITEM_NAME_CHECK)))
    def get_item_price(self):
        return WebDriverWait(self.driver, timeout=10).until(
            EC.element_to_be_clickable((By.XPATH, self.ITEM_PRICE_CHECK)))
    def get_place_order_bnt(self):
        return WebDriverWait(self.driver, timeout=10).until(
            EC.element_to_be_clickable((By.XPATH, self.PLACE_ORDER_BUTTON)))

    # actions
    def check_cart_item_name(self):
        name_text = self.get_item_name().text
        print(name_text)
    def check_cart_item_price(self):
        price_text = self.get_item_price().text
        print(price_text)
    def click_place_order_btn(self):
        self.get_place_order_bnt().click()
        print('Нажали кнопку')

    # Method

    def place_order(self):
        self.get_current_url()
        # Выводим имя товара
        self.check_cart_item_name()
        print("-----------------------------------")
        # Выводим цену товара
        self.check_cart_item_price()
        print("-----------------------------------")
        self.click_place_order_btn()