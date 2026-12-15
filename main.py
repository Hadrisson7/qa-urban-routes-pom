from selenium import webdriver

import data
import helpers
from pages import UrbanRoutesPage


class TestUrbanRoutes:
    @classmethod
    def setup_class(cls):
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome()
        cls.driver.implicitly_wait(5)

        # Revisa que la URL no ha expirado
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Conectado al servidor de Urban Routes")
        else:
            print("No se puede conectar a Urban Routes, verifica que el servidor esté encendido.")

    def test_set_route(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        page.set_route(data.ADDRESS_FROM, data.ADDRESS_TO)
        assert page.get_from() == data.ADDRESS_FROM
        assert page.get_to() == data.ADDRESS_TO

    def test_select_plan(self):
        page = UrbanRoutesPage(self.driver)
        page.click_call_taxi_button()
        page.select_comfort_rate()
        assert page.get_selected_rate_name() == "Comfort"

    def test_fill_phone_number(self):
        page = UrbanRoutesPage(self.driver)
        page.request_phone_code(data.PHONE_NUMBER)
        # El código solo se puede recuperar después de solicitarlo en la aplicación
        code = helpers.retrieve_phone_code(self.driver)
        page.confirm_phone_code(code)
        assert page.get_saved_phone_number() == data.PHONE_NUMBER

    def test_fill_card(self):
        page = UrbanRoutesPage(self.driver)
        page.add_card(data.CARD_NUMBER, data.CARD_CODE)
        assert page.get_payment_method_type() == "Tarjeta"

    def test_comment_for_driver(self):
        page = UrbanRoutesPage(self.driver)
        page.set_comment(data.MESSAGE_FOR_DRIVER)
        assert page.get_comment() == data.MESSAGE_FOR_DRIVER

    def test_order_blanket_and_handkerchiefs(self):
        page = UrbanRoutesPage(self.driver)
        page.click_blanket_and_tissues_switch()
        assert page.is_blanket_and_tissues_selected()

    def test_order_2_ice_creams(self):
        page = UrbanRoutesPage(self.driver)
        page.add_ice_creams(2)
        assert page.get_ice_cream_quantity() == "2"

    def test_car_search_model_appears(self):
        page = UrbanRoutesPage(self.driver)
        page.set_comment(data.MESSAGE_FOR_DRIVER)
        page.click_order_taxi_button()
        assert page.is_car_search_modal_displayed()

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
