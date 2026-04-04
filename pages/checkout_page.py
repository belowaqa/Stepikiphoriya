from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from base.base import Base

class Checkout(Base):

    url = "https://iphoriya.ru/checkout"

    # city locators
    CITY_LOCATOR = "//a[@data-postcode='607623']"
    NEXT_BUTTON_LOCATOR = "//button[@class='next-step button-main']"

    # delivery locators

    # payment locators
    CREDIT_LOCATOR = "//span[text()='В кредит']"
    CASH_LOCATOR = "//span[text()='Наличными']"

    # FIO locators
    LASTNAME_LOCATOR = "//input[@id='billing_last_name']"
    FIRSTNAME_LOCATOR = "//input[@id='billing_first_name']"
    MIDDLENAME_LOCATOR = "//input[@id='billing_middle_name']"
    PHONE_LOCATOR = "//input[@id='billing_phone']"
    EMAIL_LOCATOR = "//input[@id='billing_email']"
    ADDRESS_LOCATOR = "//input[@id='billing_address_1']"
    ORDER_COMMENTS_LOCATOR = "//textarea[@id='order_comments']"

    #Final page item name and price
    FINAL_NAME_LOCATOR = "//span[@class='product-name']"
    FINAL_PRICE_LOCATOR = "(//span[@class='woocommerce-Price-amount amount'])[4]"

    # getters
    def get_city(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.CITY_LOCATOR)))
    def get_next_button(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.NEXT_BUTTON_LOCATOR)))
    def get_credit_card(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.CREDIT_LOCATOR)))
    def get_cash_card(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.CASH_LOCATOR)))
    def get_lastname_field(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.LASTNAME_LOCATOR)))
    def get_firstname_field(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.FIRSTNAME_LOCATOR)))
    def get_middlename_field(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.MIDDLENAME_LOCATOR)))
    def get_phone_field(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.PHONE_LOCATOR)))
    def get_email_field(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.EMAIL_LOCATOR)))
    def get_address_field(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.ADDRESS_LOCATOR)))
    def get_comments_field(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.ORDER_COMMENTS_LOCATOR)))
    def get_final_name_item(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.FINAL_NAME_LOCATOR)))
    def get_final_price_item(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.FINAL_PRICE_LOCATOR)))



    # actions
    def click_on_city(self):
        self.get_city().click()

    def click_on_next_button(self):
        self.get_next_button().click()
        print('Идем в следующий раздел')

    def click_on_credit_card(self):
        self.get_credit_card().click()
        print('Выбираем кредит')

    def click_on_cash_card(self):
        self.get_cash_card().click()
        print('Выбираем наличные')

    def input_lastname(self, lastname):
        self.get_lastname_field().click()
        self.get_lastname_field().send_keys(lastname)

    def input_firstname(self, firstname):
        self.get_firstname_field().click()
        self.get_firstname_field().send_keys(firstname)

    def input_middlename(self, middlename):
        self.get_middlename_field().click()
        self.get_middlename_field().send_keys(middlename)

    def input_phone(self, phone_number):
        self.get_phone_field().click()
        self.get_phone_field().send_keys(phone_number)

    def input_email(self, email):
        self.get_email_field().click()
        self.get_email_field().send_keys(email)

    def input_address(self, address):
        self.get_address_field().click()
        self.get_address_field().send_keys(address)

    def input_comment(self, comment):
        self.get_comments_field().click()
        self.get_comments_field().send_keys(comment)

    def get_final_name_text(self):
        final_name = self.get_final_name_item().text
        print(f"Вы выбрали {final_name}")
        return final_name

    def get_final_price_text(self):
        final_price = self.get_final_price_item().text
        print(f"Цена айфона {final_price}")
        return final_price

    # Methods

    def checkout_process(self):
        self.get_current_url()
        # 1. Проходим шаги доставки
        self.click_on_next_button()
        self.wait_for_loader()
        print("-----------------------------------")
        # 2. Выбираем оплату
        self.click_on_next_button()
        self.click_on_credit_card()
        self.wait_for_loader()
        print("-----------------------------------")
        # 3. Переходим к вводу данных
        self.click_on_next_button()
        self.wait_for_loader()
        print("-----------------------------------")
        # 4. Заполняем поля
        self.input_lastname('Старовойтов')
        self.input_firstname('Алексей')
        self.input_middlename('Федорович')
        self.input_phone('8916562992')
        self.input_email('test@rambler.ru')
        self.input_comment('Хочу чтобы доставили телефон как можно раньше')
        print("-----------------------------------")
        # Делаем скриншот заполненных полей
        self.get_screenshot()
        self.wait_for_loader()

        # 5. Выводим информацию о товаре в консоль
        self.click_on_next_button()
        print("--- ФИНАЛЬНЫЕ ДАННЫЕ ИЗ КОРЗИНЫ ---")
        self.get_final_name_text()
        self.get_final_price_text()
        self.get_screenshot()
        print("-----------------------------------")



