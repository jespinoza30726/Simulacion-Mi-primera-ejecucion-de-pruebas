import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from page_objects import LoginPage, SecureAreaPage, DropdownPage, CheckboxesPage, BASE_URL

class Setup(unittest.TestCase):

    def setUp(self):
        print("\n--- Configurando WebDriver ---")
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        self.driver = webdriver.Chrome(options=chrome_options) 
        self.driver.implicitly_wait(10) 
        self.driver.maximize_window()

    def tearDown(self):
        print("--- Cerrando WebDriver ---")
        self.driver.quit()

class TestFunctional(Setup):

    def test_tc_001_successful_login(self):
        print("Ejecutando TC-001: Login Exitoso.")
        
        login_page = LoginPage(self.driver)
        login_page.go_to_url("/login")
        
        login_page.login("tomsmith", "SuperSecretPassword!")
        
        secure_area = SecureAreaPage(self.driver)
        self.assertIn("/secure", self.driver.current_url, "TC-001 Fallido: No se redireccionó al área segura.")
        self.assertIn("You logged into a secure area!", secure_area.get_flash_message(), "TC-001 Fallido: Mensaje de éxito incorrecto.")
        print("TC-001 Exitoso.")


    def test_tc_002_failed_login(self):
        print("Ejecutando TC-002: Login Fallido.")

        login_page = LoginPage(self.driver)
        login_page.go_to_url("/login")
        
        login_page.login("usuario_erroneo", "clave_mala")
        
        self.assertIn("/login", self.driver.current_url, "TC-002 Fallido: Fue redirigido a pesar de las credenciales incorrectas.")
        
        flash_message = login_page.get_flash_message()
        self.assertTrue("Your username is invalid!" in flash_message or "Your password is invalid!" in flash_message, 
                        f"TC-002 Fallido: Mensaje de error incorrecto: {flash_message}")
        print("TC-002 Exitoso.")


    def test_tc_003_logout(self):
        print("Ejecutando TC-003: Cierre de Sesión.")

        login_page = LoginPage(self.driver)
        login_page.go_to_url("/login")
        login_page.login("tomsmith", "SuperSecretPassword!")
        
        secure_area = SecureAreaPage(self.driver)
        
        secure_area.logout()
        
        self.assertIn("/login", self.driver.current_url, "TC-003 Fallido: No se redireccionó a la página de Login.")
        
        flash_message = login_page.get_flash_message()
        self.assertIn("You logged out of the secure area!", flash_message, "TC-003 Fallido: Mensaje de logout incorrecto.")
        print("TC-003 Exitoso.")


    def test_tc_004_select_option_1(self):
        print("Ejecutando TC-004: Dropdown Opción 1.")

        dropdown_page = DropdownPage(self.driver)
        dropdown_page.go_to_url("/dropdown")
        
        dropdown_page.select_option_by_text("Option 1")
        
        selected_text = dropdown_page.get_selected_option()
        self.assertEqual("Option 1", selected_text, f"TC-004 Fallido: Se seleccionó {selected_text} en lugar de Option 1.")
        print("TC-004 Exitoso.")


    def test_tc_005_select_option_2(self):
        print("Ejecutando TC-005: Dropdown Opción 2.")

        dropdown_page = DropdownPage(self.driver)
        dropdown_page.go_to_url("/dropdown")
        
        dropdown_page.select_option_by_text("Option 2")
        
        selected_text = dropdown_page.get_selected_option()
        self.assertEqual("Option 2", selected_text, f"TC-005 Fallido: Se seleccionó {selected_text} en lugar de Option 2.")
        print("TC-005 Exitoso.")


    def test_tc_006_check_checkbox_1(self):
        print("Ejecutando TC-006: Checkbox 1.")

        checkbox_page = CheckboxesPage(self.driver)
        checkbox_page.go_to_url("/checkboxes")
        
        initial_state = checkbox_page.get_checkbox_state(0)
        self.assertFalse(initial_state, "TC-006 Fallido: El Checkbox 1 ya estaba marcado inicialmente.")
        
        checkbox_page.click_checkbox_1()
        
        final_state = checkbox_page.get_checkbox_state(0)
        self.assertTrue(final_state, "TC-006 Fallido: El Checkbox 1 no se marcó después del clic.")
        print("TC-006 Exitoso.")


if __name__ == '__main__':
    unittest.main(verbosity=2)