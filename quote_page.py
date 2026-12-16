from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait


class QuotePage:
    """Page object. Uses explicit waits only, never sleep."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def sign_in(self, url, username, password):
        self.driver.get(url)
        self._type("username", username)
        self._type("password", password)
        self.driver.find_element(By.ID, "sign-in").click()

    def request_quote(self, name, age, cover):
        self._type("name", name)
        self._type("age", age)
        self._type("cover", cover)
        self.driver.find_element(By.ID, "get-quote").click()

    def wait_for_text(self, element_id, text):
        self.wait.until(ec.text_to_be_present_in_element((By.ID, element_id), text))

    def _type(self, element_id, value):
        field = self.wait.until(ec.visibility_of_element_located((By.ID, element_id)))
        field.clear()
        field.send_keys(str(value))
