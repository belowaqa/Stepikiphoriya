from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from base.base import Base


class SelectPage(Base):
    url = 'https://iphoriya.ru/product-category/iphone/iphone-17'
    # locators

    MODEL_IPHONE17 = "//div[contains(@class, 'woocommerce-loop-category__title')]/a[@title='iPhone 17']"

    # getters
    def get_iphone_17(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.MODEL_IPHONE17)))

    # actions
    def click_on_iphone_17(self):
        self.get_iphone_17().click()
        print('click on iphone 17')

    # Method

    def choose_iphone(self):
        self.get_current_url()
        self.click_on_iphone_17()
        print("-----------------------------------")