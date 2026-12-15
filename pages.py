from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class UrbanRoutesPage:
    FROM_FIELD = (By.ID, 'from')
    TO_FIELD = (By.ID, 'to')
    COMFORT_RATE_CARD = (By.XPATH, '//div[contains(text(), "Comfort")]')
    CALL_TAXI_BUTTON = (By.XPATH, '//button[contains(text(), "Pedir un taxi")]')
    SELECTED_RATE_CARD = (By.XPATH, '//div[@class="tcard active"]//div[@class="tcard-title"]')

    PHONE_NUMBER_MODAL_BUTTON = (By.XPATH, '//div[@class="np-button"]//div[contains(text(), "Número de teléfono")]')
    PHONE_NUMBER_FIELD = (By.ID, 'phone')
    PHONE_NEXT_BUTTON = (By.CSS_SELECTOR, '.full')
    SMS_CODE_FIELD = (By.ID, 'code')
    PHONE_CONFIRM_BUTTON = (By.XPATH, '//button[contains(text(), "Confirmar")]')
    SAVED_PHONE_NUMBER = (By.CLASS_NAME, 'np-text')

    PAYMENT_METHOD_MODAL_BUTTON = (By.XPATH, '//div[@class="pp-button filled"]//div[contains(text(), "Método de pago")]')
    ADD_CARD_BUTTON = (By.XPATH, '//div[contains(text(), "Agregar tarjeta")]')
    CARD_NUMBER_FIELD = (By.ID, 'number')
    CARD_CODE_FIELD = (By.XPATH, '//input[@class="card-input" and @id="code"]')
    ADD_CARD_CONFIRM_BUTTON = (By.XPATH, '//button[contains(text(), "Agregar")]')
    CLOSE_CARD_MODAL_BUTTON = (By.XPATH, '//div[@class="payment-picker open"]//button[@class="close-button section-close"]')
    SAVED_PAYMENT_METHOD_TYPE = (By.CLASS_NAME, 'pp-value-text')

    COMMENT_FIELD = (By.ID, 'comment')
    BLANKET_AND_TISSUES_SWITCH = (By.CLASS_NAME, 'switch')
    BLANKET_AND_TISSUES_SWITCH_STATE = (By.CLASS_NAME, 'switch-input')
    ICE_CREAM_PLUS_BUTTON = (By.CLASS_NAME, 'counter-plus')
    ICE_CREAM_COUNTER_VALUE = (By.CLASS_NAME, 'counter-value')

    ORDER_TAXI_BUTTON = (By.CLASS_NAME, 'smart-button-wrapper')
    CAR_SEARCH_MODAL = (By.CLASS_NAME, 'order-body')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # ---------- Utilidades ----------
    def find_element(self, locator):
        """Espera a que el elemento esté presente y lo devuelve."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def click_element(self, locator):
        """Espera a que el elemento sea clicable y hace clic."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    # ---------- Ruta ----------
    def set_from(self, address):
        self.find_element(self.FROM_FIELD).send_keys(address)

    def set_to(self, address):
        self.find_element(self.TO_FIELD).send_keys(address)

    def set_route(self, address_from, address_to):
        self.set_from(address_from)
        self.set_to(address_to)

    def get_from(self):
        return self.find_element(self.FROM_FIELD).get_attribute('value')

    def get_to(self):
        return self.find_element(self.TO_FIELD).get_attribute('value')

    # ---------- Tarifa ----------
    def click_call_taxi_button(self):
        self.click_element(self.CALL_TAXI_BUTTON)

    def select_comfort_rate(self):
        self.click_element(self.COMFORT_RATE_CARD)

    def get_selected_rate_name(self):
        return self.find_element(self.SELECTED_RATE_CARD).text

    # ---------- Teléfono ----------
    def open_phone_modal(self):
        self.click_element(self.PHONE_NUMBER_MODAL_BUTTON)

    def set_phone_number(self, phone):
        self.find_element(self.PHONE_NUMBER_FIELD).send_keys(phone)

    def click_phone_next_button(self):
        self.click_element(self.PHONE_NEXT_BUTTON)

    def request_phone_code(self, phone):
        """Abre el modal, escribe el teléfono y pide el código SMS."""
        self.open_phone_modal()
        self.set_phone_number(phone)
        self.click_phone_next_button()

    def confirm_phone_code(self, code):
        """Escribe el código SMS y confirma el teléfono."""
        self.find_element(self.SMS_CODE_FIELD).send_keys(code)
        self.click_element(self.PHONE_CONFIRM_BUTTON)

    def get_saved_phone_number(self):
        return self.find_element(self.SAVED_PHONE_NUMBER).text

    # ---------- Tarjeta ----------
    def open_payment_method_modal(self):
        self.click_element(self.PAYMENT_METHOD_MODAL_BUTTON)

    def click_add_card_button(self):
        self.click_element(self.ADD_CARD_BUTTON)

    def set_card_number(self, number):
        self.find_element(self.CARD_NUMBER_FIELD).send_keys(number)

    def set_card_code(self, code):
        card_code = self.find_element(self.CARD_CODE_FIELD)
        card_code.send_keys(code)
        # Se pierde el foco para que el botón "Agregar" se habilite
        card_code.send_keys(Keys.TAB)

    def add_card(self, number, code):
        """Agrega una tarjeta como método de pago y cierra el modal."""
        self.open_payment_method_modal()
        self.click_add_card_button()
        self.set_card_number(number)
        self.set_card_code(code)
        self.click_element(self.ADD_CARD_CONFIRM_BUTTON)
        self.click_element(self.CLOSE_CARD_MODAL_BUTTON)

    def get_payment_method_type(self):
        return self.find_element(self.SAVED_PAYMENT_METHOD_TYPE).text

    # ---------- Comentario ----------
    def set_comment(self, message):
        comment_field = self.find_element(self.COMMENT_FIELD)
        comment_field.clear()
        comment_field.send_keys(message)

    def get_comment(self):
        return self.find_element(self.COMMENT_FIELD).get_attribute('value')

    # ---------- Manta y pañuelos ----------
    def click_blanket_and_tissues_switch(self):
        self.click_element(self.BLANKET_AND_TISSUES_SWITCH)

    def is_blanket_and_tissues_selected(self):
        return self.find_element(self.BLANKET_AND_TISSUES_SWITCH_STATE).is_selected()

    # ---------- Helados ----------
    def add_ice_creams(self, quantity):
        """Suma la cantidad de helados indicada."""
        for _ in range(quantity):
            self.click_element(self.ICE_CREAM_PLUS_BUTTON)

    def get_ice_cream_quantity(self):
        return self.find_element(self.ICE_CREAM_COUNTER_VALUE).text

    # ---------- Pedido ----------
    def click_order_taxi_button(self):
        self.click_element(self.ORDER_TAXI_BUTTON)

    def is_car_search_modal_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.CAR_SEARCH_MODAL)
        ).is_displayed()
