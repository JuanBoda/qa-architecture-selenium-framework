from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.components import Button, InputField, Table


class ComponentCatalogPage(BasePage):
    """
    Demo page that represents an enterprise catalog of reusable components.
    The focus is to show how a framework can validate technical convergence across products.
    """

    COMPONENT_NAME_INPUT = (By.ID, "component-name")
    PRODUCT_AREA_INPUT = (By.ID, "product-area")
    COMPLIANCE_STATUS_INPUT = (By.ID, "compliance-status")
    REGISTER_BUTTON = (By.ID, "register-component")
    COMPONENT_TABLE = (By.ID, "component-table")
    SUCCESS_MESSAGE = (By.ID, "success-message")

    def __init__(self, driver):
        super().__init__(driver)
        self.component_name = InputField(driver, self.COMPONENT_NAME_INPUT)
        self.product_area = InputField(driver, self.PRODUCT_AREA_INPUT)
        self.compliance_status = InputField(driver, self.COMPLIANCE_STATUS_INPUT)
        self.register_button = Button(driver, self.REGISTER_BUTTON)
        self.component_table = Table(driver, self.COMPONENT_TABLE)

    def register_component(self, name, product_area, compliance_status):
        self.component_name.type_text(name)
        self.product_area.type_text(product_area)
        self.compliance_status.type_text(compliance_status)
        self.register_button.click()

    def success_message_text(self):
        return self.find_visible_element(self.SUCCESS_MESSAGE).text

    def table_values(self):
        return self.component_table.get_cell_texts()
