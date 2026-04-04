from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from base.base import Base

class FiltersPage(Base):

    url = "https://iphoriya.ru/product-category/iphone/iphone-17"

    # locators

    # price filters
    MAX_PRICE_FILTER = "//input[@id='max_price']"
    MIN_PRICE_FILTER = "//input[@id='min_price']"
    FILTER_BUTTON = "//button[@class='button button-main']"

    # sim locator
    SIM_ESIM_LOCATOR = "//li[contains(., 'SIM + eSIM')]"

    # color locator
    GREEN_COLOR_LOCATOR = "//a[@style='background: #BABB9F;']"

    # iphone locator
    IPHONE_LOCATOR = "//div[contains(@class, 'grow space-y-3')]//a[contains(., 'Apple iPhone 17')]"

    IPHONE_PRICE_LOCATOR = "//span[@x-bind='price']"

    CART_LOCATOR = "//button[@data-product_id='105543']"

    CART_COUNT_LOCATOR = "//span[@id='mini-cart-quantity']"

    # getters

    def get_max_price_field(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.MAX_PRICE_FILTER)))
    def get_min_price_field(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.MIN_PRICE_FILTER)))
    def get_filter_button(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.FILTER_BUTTON)))
    def get_sim_esim(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.SIM_ESIM_LOCATOR)))
    def get_green_color(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.GREEN_COLOR_LOCATOR)))
    def get_iphone_info(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.IPHONE_LOCATOR)))
    def get_iphone_price(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.IPHONE_PRICE_LOCATOR)))
    def get_cart_btn(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.CART_LOCATOR)))

    # actions

    def input_max_price_field(self, max_price):
        field = self.get_max_price_field()
        field.clear()
        field.send_keys(max_price)
        print('Set max price')

    def input_min_price_field(self, min_price):
        field = self.get_min_price_field()
        field.clear()
        field.send_keys(min_price)
    def click_in_filter_btn(self):
        self.get_filter_button().click()
        print('Set min price')
        WebDriverWait(self.driver, 10).until(
            EC.url_contains("min_price=70000"))
    def choose_sim(self):
        self.get_sim_esim().click()
        print('Set sim esim')
    def choose_green_color(self):
        self.get_green_color().click()
        print('Set green color')
    def get_iphone_name(self):
        print(f'Выбрали устройство: {self.get_iphone_info().text}')
    def check_price(self):
        price_text = self.get_iphone_price().text
        price = int(price_text.replace(" ", ""))
        assert 70000 <=price <= 75000, f"Цена {price} вышла за пределы фильтра!"
        print(f"Успех! Цена {price} входит в диапазон до 75000")
    def click_cart_btn(self):
        self.get_cart_btn().click()
        print('click cart btn')
        WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element((By.XPATH, self.CART_COUNT_LOCATOR), "1"))

        cart_count = self.driver.find_element(By.XPATH, self.CART_COUNT_LOCATOR).text
        assert cart_count == "1", f"Ошибка! Ожидали 1 товар, а в корзине: {cart_count}"
        print(f"Assert пройден удачно : счетчик корзины обновился до {cart_count}")


        # Methods

    def filtered_iphone(self):
        self.get_current_url()
        print("-----------------------------------")
        # Выставляем цену
        self.input_max_price_field('75000')
        self.input_min_price_field('70000')
        self.click_in_filter_btn()
        print("-----------------------------------")
        # Выбираем вариант сим
        self.choose_sim()
        print("-----------------------------------")
        # Выбираем цвет
        self.choose_green_color()
        print("-----------------------------------")
        # Выводим название телефона и цену
        self.get_iphone_name()
        self.check_price()
        print("-----------------------------------")
        self.click_cart_btn()
        self.go_to_cart_btn()
        self.get_screenshot()




