from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import Credentials
from locators import Registration_Locators


class TestLogin:
    
    # Вход по кнопке «Войти в аккаунт» на главной странице
    def test_login_main_button(self, driver):    

        driver.get("https://stellarburgers.education-services.ru/")

        driver.find_element(*Registration_Locators.LOGIN_MAIN_BUTTON).click()
        WebDriverWait(driver, 8).until(EC.visibility_of_element_located(Registration_Locators.REGISTER_LINK))

        driver.find_element(*Registration_Locators.EMAIL_FIELD).send_keys(Credentials.email)
        driver.find_element(*Registration_Locators.PASSWORD_FIELD).send_keys(Credentials.password)
        driver.find_element(*Registration_Locators.REGISTER_BUTTON).click()
        WebDriverWait(driver, 8).until(EC.visibility_of_element_located(Registration_Locators.ORDER_BUTTON))

        assert driver.find_element(Registration_Locators.ORDER_BUTTON).is_displayed()
