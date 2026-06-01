from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BaseComponent:
    """
    Represents a reusable UI component such as a button, input, or table.
    This layer helps keep shared component behavior consistent across products.
    """

    def __init__(self, driver, locator):
        self.driver = driver
        self.locator = locator
        self.wait = WebDriverWait(driver, 10)

    @property
    def element(self) -> WebElement:
        return self.wait.until(EC.visibility_of_element_located(self.locator))


class Button(BaseComponent):
    def click(self):
        self.wait.until(EC.element_to_be_clickable(self.locator)).click()


class InputField(BaseComponent):
    def type_text(self, text):
        self.element.clear()
        self.element.send_keys(text)

    @property
    def value(self):
        return self.element.get_attribute("value")


class Table(BaseComponent):
    def get_row_count(self):
        return len(self.element.find_elements(By.TAG_NAME, "tr"))

    def get_cell_texts(self):
        return [
            cell.text
            for cell in self.element.find_elements(By.CSS_SELECTOR, "tbody td")
        ]
