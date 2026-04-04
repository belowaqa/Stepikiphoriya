from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from base.base import Base


class MainPage(Base):

    url = "https://iphoriya.ru/"
    def __init__(self, driver):
        super().__init__(driver)

    # Locators
    IPHONE_LOCATOR = "//ul[@id='menu-osnovnoe-menyu-1']//a[contains(text(), 'iPhone')]"

    # getters
    def get_iphone(self):
        return WebDriverWait(self.driver, timeout=10).until(
            EC.element_to_be_clickable((By.XPATH, self.IPHONE_LOCATOR)))

    # actions
    def click_on_iphone(self):
        self.get_iphone().click()
        print('click on Iphone')


    # Methods
    def go_to_iphone(self):
        self.driver.get(self.url)
        self.get_current_url()
        self.click_on_iphone()
        print('Move to Iphone list')
        print("-----------------------------------")