import datetime
import os

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class Base():
    def __init__(self, driver):
        self.driver = driver


    """Method get current URL"""

    def get_current_url(self):
        get_url = self.driver.current_url
        print("Current url " + get_url)


    """Method screenshot"""

    def get_screenshot(self):
        now_date = datetime.datetime.now().strftime("%H:%M:%S-%Y.%m.%d")
        name_screenshot = 'screenshot' + now_date + '.png'
        # self.driver.save_screenshot('/Users/a123/Documents/Python projects/Stepikiphoriya/screenshot/' + name_screenshot)
        path = os.path.join(os.getcwd(), 'screenshots')  # Путь к папке screenshots в проекте
        if not os.path.exists(path):
            os.makedirs(path)
        self.driver.save_screenshot(os.path.join(path, name_screenshot))


    CART_BUTTON_LOCATOR = "//a[@title='Перейти в корзину']"
    def get_cart_button(self):
        return WebDriverWait(self.driver, timeout=10).until(
            EC.element_to_be_clickable((By.XPATH, self.CART_BUTTON_LOCATOR)))

    def click_on_cart_button(self):
        self.get_cart_button().click()
        print('Move to Cart')

    def go_to_cart_btn(self):
        self.get_cart_button().click()

    LOADER = "//div[@x-bind='loader']"
    def wait_for_loader(self):
        # Жду, пока у лоадера в атрибуте style появится "display: none"
        WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element_attribute((By.XPATH, self.LOADER), "style", "display: none"))