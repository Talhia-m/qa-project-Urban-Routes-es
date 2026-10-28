import data
from selenium import webdriver

from pages import UrbanRoutesPage


class TestUrbanRoutes:
    driver = None

    @classmethod
    def setup_class(cls):
        # no lo modifiques, ya que necesitamos un registro adicional habilitado para recuperar el código de confirmación del teléfono
        options = webdriver.ChromeOptions()
        options.set_capability(
            "goog:loggingPrefs", {"performance": "ALL"}
        )
        cls.driver = webdriver.Chrome(options=options)

    def test_set_route(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.open(data.urban_routes_url)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

    def test_select_comfort(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.open(data.urban_routes_url)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_request_taxi()
        routes_page.select_comfort()

        assert routes_page.is_comfort_selected()

    def test_set_phone_number(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.open(data.urban_routes_url)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_request_taxi()
        routes_page.select_comfort()
        routes_page.set_phone_number(data.phone_number)

        actual_phone = routes_page.get_phone_number()
        assert actual_phone.replace(" ", "") == (
            data.phone_number.replace(" ", "")
        )

    def test_add_card(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.open(data.urban_routes_url)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_request_taxi()
        routes_page.set_phone_number(data.phone_number)
        routes_page.add_card(data.card_number, data.card_code)

        routes_page.wait_for_card_payment()

        assert "tarjeta" in routes_page.get_payment_method().lower()

    def test_set_message(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.open(data.urban_routes_url)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_request_taxi()
        routes_page.select_comfort()
        routes_page.set_message(data.message_for_driver)

        assert routes_page.get_message() == data.message_for_driver

    def test_select_blanket(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.open(data.urban_routes_url)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_request_taxi()
        routes_page.select_comfort()
        routes_page.select_blanket()

        assert routes_page.is_blanket_selected()

    def test_add_two_ice_creams(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.open(data.urban_routes_url)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_request_taxi()
        routes_page.select_comfort()
        routes_page.add_two_ice_creams()

        assert routes_page.get_ice_cream_count() == 2

    def test_book_taxi(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.open(data.urban_routes_url)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_request_taxi()
        routes_page.select_comfort()
        routes_page.set_phone_number(data.phone_number)
        routes_page.add_card(data.card_number, data.card_code)
        routes_page.set_message(data.message_for_driver)
        routes_page.select_blanket()
        routes_page.add_two_ice_creams()
        routes_page.book_taxi()

        assert routes_page.wait_for_taxi_search() == "Buscar automóvil"

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
