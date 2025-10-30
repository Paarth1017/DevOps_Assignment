import unittest
import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestDjangoLoginApp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """Initialize WebDriver"""
        # Get app URL from environment
        cls.app_url = os.getenv('APP_URL', 'http://127.0.0.1:8000')
        
        chrome_options = Options()
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        cls.driver = webdriver.Chrome(options=chrome_options)
        cls.wait = WebDriverWait(cls.driver, 10)

    @classmethod
    def tearDownClass(cls):
        """Cleanup after tests"""
        cls.driver.quit()

    def test_01_register_user(self):
        """Test user registration with a different user (not ITB744)"""
        self.driver.get(f"{self.app_url}/register/")

        username_field = self.driver.find_element(By.NAME, 'username')
        password_field = self.driver.find_element(By.NAME, 'password')
        confirm_password_field = self.driver.find_element(By.NAME, 'confirm_password')

        # Register a test user (NOT ITB744 - that's for your faculty)
        username_field.send_keys('TestUser001')
        password_field.send_keys('TestPass123')
        confirm_password_field.send_keys('TestPass123')

        submit_btn = self.driver.find_element(By.TAG_NAME, 'button')
        submit_btn.click()

        time.sleep(2)
        # Should redirect to login page after successful registration
        self.assertIn('login', self.driver.current_url)

    def test_02_login_user(self):
        """Test login with ITB744 (the user your faculty will create)"""
        self.driver.get(f"{self.app_url}/login/")

        username_field = self.driver.find_element(By.NAME, 'username')
        password_field = self.driver.find_element(By.NAME, 'password')

        # Login with ITB744 - the credentials your faculty will use
        username_field.send_keys('ITB744')
        password_field.send_keys('REPLACE_WITH_RISHI_PASSWORD')

        submit_btn = self.driver.find_element(By.TAG_NAME, 'button')
        submit_btn.click()

        time.sleep(2)
        # Should redirect to home page after successful login
        self.assertIn('home', self.driver.current_url)

    def test_03_verify_home_page(self):
        """Verify home page shows welcome message"""
        self.driver.get(f"{self.app_url}/home/")
        
        # Check if page contains "How are you" message
        page_text = self.driver.page_source
        self.assertIn('How are you', page_text)

    def test_04_logout(self):
        """Test logout functionality"""
        self.driver.get(f"{self.app_url}/home/")
        
        # Find and click logout link
        logout_link = self.driver.find_element(By.LINK_TEXT, 'Logout')
        logout_link.click()
        
        time.sleep(2)
        # Should redirect to login page after logout
        self.assertIn('login', self.driver.current_url)


if __name__ == '__main__':
    unittest.main()