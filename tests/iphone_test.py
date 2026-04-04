from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from pages.filters_page import FiltersPage
from pages.main_page import MainPage
from pages.select_Page import SelectPage
from pages.cart_page import CartPage
from pages.checkout_page import Checkout

def test_iphone():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", False)
    options.add_argument("--guest")
    options.add_argument("--window-size=1920,1080")
    # options.add_argument("--headless")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    print('Start test 1')

    mi = MainPage(driver)
    mi.go_to_iphone()
    print('Finish test 1')
    print("-----------------------------------")
    print('Start test 2')

    iphone_17 = SelectPage(driver)
    iphone_17.choose_iphone()
    print('Finish test 2')
    print("-----------------------------------")
    print('Start test 3')

    filter_test = FiltersPage(driver)
    filter_test.filtered_iphone()

    print('Finish test 3')
    print("-----------------------------------")
    print('Start test 4')

    cart = CartPage(driver)
    cart.place_order()

    print('Finish test 4')
    print("-----------------------------------")
    print('Start test 5')

    checkout_order = Checkout(driver)
    checkout_order.checkout_process()

    print('Finish test 5')
    driver.quit()
