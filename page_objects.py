from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

BASE_URL = "https://the-internet.herokuapp.com"

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def go_to_url(self, path=""):
        url = f"{BASE_URL}{path}"
        self.driver.get(url)

    def find_element(self, by, value):
        return self.wait.until(EC.presence_of_element_located((by, value)))


class LoginPage(BasePage):
    USERNAME_FIELD = (By.ID, "username")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "#login button")
    FLASH_MESSAGE = (By.ID, "flash")

    def login(self, username, password):
        self.find_element(*self.USERNAME_FIELD).send_keys(username)
        self.find_element(*self.PASSWORD_FIELD).send_keys(password)
        self.find_element(*self.LOGIN_BUTTON).click()

    def get_flash_message(self):
        return self.find_element(*self.FLASH_MESSAGE).text

class SecureAreaPage(BasePage):
    LOGOUT_BUTTON = (By.CSS_SELECTOR, ".button.secondary")
    FLASH_MESSAGE = (By.ID, "flash")

    def get_flash_message(self):
        return self.find_element(*self.FLASH_MESSAGE).text

    def logout(self):
        self.find_element(*self.LOGOUT_BUTTON).click()

class DropdownPage(BasePage):
    DROPDOWN = (By.ID, "dropdown")

    def select_option_by_text(self, option_text):
        dropdown_element = self.find_element(*self.DROPDOWN)
        select = Select(dropdown_element)
        select.select_by_visible_text(option_text)

    def get_selected_option(self):
        dropdown_element = self.find_element(*self.DROPDOWN)
        select = Select(dropdown_element)
        return select.first_selected_option.text

class CheckboxesPage(BasePage):
    # Localizadores
    CHECKBOXES = (By.CSS_SELECTOR, "#checkboxes input[type='checkbox']")
    CHECKBOX_1 = (By.XPATH, "//form[@id='checkboxes']/input[1]")

    def get_checkbox_state(self, index):
        checkboxes = self.driver.find_elements(*self.CHECKBOXES)
        return checkboxes[index].is_selected()

    def click_checkbox_1(self):
        self.find_element(*self.CHECKBOX_1).click()
