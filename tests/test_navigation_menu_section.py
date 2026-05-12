from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import Credentials
from locators import Registration_Locators


class TestNavigationMenuSection:
    
    # Переход из раздела «Булки» в раздел «Соусы»
    def test_buns_to_sauces(self, driver):    

        driver.get("https://stellarburgers.education-services.ru/")

        driver.find_element(*Registration_Locators.LOGIN_MAIN_BUTTON).click()
        WebDriverWait(driver, 8).until(EC.visibility_of_element_located(Registration_Locators.REGISTER_LINK))

        driver.find_element(*Registration_Locators.EMAIL_FIELD).send_keys(Credentials.email)
        driver.find_element(*Registration_Locators.PASSWORD_FIELD).send_keys(Credentials.password)
        driver.find_element(*Registration_Locators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 8).until(EC.visibility_of_element_located(Registration_Locators.ORDER_BUTTON))

        driver.find_element(*Registration_Locators.SAUCES_SECTION).click()
        WebDriverWait(driver, 8).until(EC.text_to_be_present_in_element(Registration_Locators.SELECTED_SECTION, "Соусы"))

        assert "Соусы" in driver.find_element(*Registration_Locators.SELECTED_SECTION).text 
    

    # Переход из раздела «Соусы» в раздел «Начинки»
    def test_sauces_to_filling(self, driver):    

        driver.get("https://stellarburgers.education-services.ru/")

        driver.find_element(*Registration_Locators.LOGIN_MAIN_BUTTON).click()
        WebDriverWait(driver, 8).until(EC.visibility_of_element_located(Registration_Locators.REGISTER_LINK))

        driver.find_element(*Registration_Locators.EMAIL_FIELD).send_keys(Credentials.email)
        driver.find_element(*Registration_Locators.PASSWORD_FIELD).send_keys(Credentials.password)
        driver.find_element(*Registration_Locators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 8).until(EC.visibility_of_element_located(Registration_Locators.ORDER_BUTTON))

        driver.find_element(*Registration_Locators.SAUCES_SECTION).click()
        WebDriverWait(driver, 8).until(EC.text_to_be_present_in_element(Registration_Locators.SELECTED_SECTION, "Соусы"))

        driver.find_element(*Registration_Locators.FILLING_SECTION).click()
        WebDriverWait(driver, 8).until(EC.text_to_be_present_in_element(Registration_Locators.SELECTED_SECTION, "Начинки"))

        assert "Начинки" in driver.find_element(*Registration_Locators.SELECTED_SECTION).text
    
    # Переход из раздела «Начинки» в раздел «Булки» 
    def test_filling_to_buns(self, driver):    

        driver.get("https://stellarburgers.education-services.ru/")

        driver.find_element(*Registration_Locators.LOGIN_MAIN_BUTTON).click()
        WebDriverWait(driver, 8).until(EC.visibility_of_element_located(Registration_Locators.REGISTER_LINK))

        driver.find_element(*Registration_Locators.EMAIL_FIELD).send_keys(Credentials.email)
        driver.find_element(*Registration_Locators.PASSWORD_FIELD).send_keys(Credentials.password)
        driver.find_element(*Registration_Locators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 8).until(EC.visibility_of_element_located(Registration_Locators.ORDER_BUTTON))

        driver.find_element(*Registration_Locators.FILLING_SECTION).click()
        WebDriverWait(driver, 8).until(EC.text_to_be_present_in_element(Registration_Locators.SELECTED_SECTION, "Начинки"))

        driver.find_element(*Registration_Locators.BUNS_SECTION).click()
        WebDriverWait(driver, 8).until(EC.text_to_be_present_in_element(Registration_Locators.SELECTED_SECTION, "Булки"))

        assert "Булки" in driver.find_element(*Registration_Locators.SELECTED_SECTION).text 