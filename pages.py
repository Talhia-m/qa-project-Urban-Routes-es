from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from helpers import retrieve_phone_code


class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    comfort_card = (
        By.XPATH,
        "//div[@class='tcard-title' and text()='Comfort']/.."
    )
    request_taxi_button = (By.CSS_SELECTOR, "button.button.round")
    phone_button = (By.CLASS_NAME, "np-button")
    phone_field = (By.ID, "phone")
    phone_next_button = (
       By.XPATH,
       "//button[text()='Siguiente']"
    )
    phone_code_field = (
        By.CSS_SELECTOR,
        ".number-picker #code"
    )

    phone_confirm_button = (
        By.XPATH,
        "//div[contains(@class, 'number-picker')]"
        "//button[text()='Confirmar']"
    )

    card_number_field = (By.ID, "number")

    card_code_field = (By.CSS_SELECTOR, ".payment-picker #code")

    card_add_button = (
        By.XPATH,
        "//div[contains(@class, 'payment-picker')]"
        "//button[text()='Agregar']"
    )
    add_card_option = (
        By.XPATH,
        "//div[@class='pp-title' and text ()='Agregar tarjeta']/.."
    )

    payment_button = (By.CLASS_NAME, "pp-button")

    message_field= (By.ID, "comment")

    blanket_switch = (
        By.XPATH,
        "//div[text()='Manta y pañuelos']/..//span"
    )
    blanket_checkbox = (
        By.XPATH,
        "//div[text()='Manta y pañuelos']/..//input")

    ice_cream_plus =(
        By.XPATH,
        "//div[text()='Helado']/..//div[@class='counter-plus']"
    )
    ice_cream_count = (
        By.XPATH,
        "//div[text()='Helado']/..//div[@class='counter-value']")

    book_taxi_button = (By.CSS_SELECTOR, "button.smart-button")

    search_taxi_title = (
        By.CSS_SELECTOR,
        ".order.shown .order-header-title"
    )

    def __init__(self, driver):
        self.driver = driver

    def open(self, url):
        self.driver.get(url)
        WebDriverWait(self.driver, 20).until(
            expected_conditions.visibility_of_element_located(self.from_field)
        )

    def wait_for_card_payment(self):
        WebDriverWait(self.driver, 20).until(
            lambda driver: "tarjeta" in self.get_payment_method().lower()
        )

    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)

    def click_request_taxi(self):
        WebDriverWait(self.driver, 20).until(
            expected_conditions.element_to_be_clickable(
                self.request_taxi_button
            )
        ).click()

    def select_comfort(self):
        WebDriverWait(self.driver, 20).until(
            expected_conditions.element_to_be_clickable(
                self.comfort_card
            )
        ).click()

    def is_comfort_selected(self):
        card = self.driver.find_element(*self.comfort_card)
        return "active" in card.get_attribute("class").split()

    def set_phone_number(self, phone_number):
        wait = WebDriverWait(self.driver, 20)

        wait.until(
            expected_conditions.element_to_be_clickable(
                self.phone_button
            )
        ).click()

        wait.until(
            expected_conditions.visibility_of_element_located(
                self.phone_field
            )
        ).send_keys(phone_number.replace(" ", ""))

        wait.until(
            expected_conditions.element_to_be_clickable(
                self.phone_next_button
            )
        ).click()

        code_field = wait.until(
            expected_conditions.visibility_of_element_located(
                self.phone_code_field
            )
        )
        code = retrieve_phone_code(self.driver)
        code_field.send_keys(code)

        wait.until(
            expected_conditions.element_to_be_clickable(
                self.phone_confirm_button
            )
        ).click()

        wait.until(
            expected_conditions.invisibility_of_element_located(
                self.phone_code_field
            )
        )

    def get_phone_number(self):
        return self.driver.find_element(*self.phone_button).text

    def add_card(self, card_number, card_code):
        wait = WebDriverWait(self.driver, 20)

        wait.until(
            expected_conditions.element_to_be_clickable(
                self.payment_button
            )
        ).click()

        wait.until(
            expected_conditions.element_to_be_clickable(
                self.add_card_option
            )
        ).click()

        wait.until(
            expected_conditions.visibility_of_element_located(
                self.card_number_field
            )
        ).send_keys(card_number)

        code_field = wait.until(
            expected_conditions.visibility_of_element_located(
                self.card_code_field
            )
        )
        code_field.send_keys(card_code)
        code_field.send_keys(Keys.TAB)

        wait.until(
            expected_conditions.element_to_be_clickable(
                self.card_add_button
            )
        ).click()

        wait.until(
            expected_conditions.invisibility_of_element_located(
                self.card_number_field
            )
        )
        wait.until(
            expected_conditions.element_to_be_clickable((
                By.CSS_SELECTOR,
                ".payment-picker.open .section.active .section-close"
            ))
        ).click()
        wait.until(
            expected_conditions.invisibility_of_element_located((
                By.CSS_SELECTOR,
                ".payment-picker.open"
            ))
        )

    def get_payment_method(self):
        return self.driver.find_element(*self.payment_button).text

    def set_message(self, message):
        field = WebDriverWait(self.driver, 20).until(
            expected_conditions.visibility_of_element_located(
                self.message_field
            )
        )
        field.clear()
        field.send_keys(message)

    def get_message(self):
        return self.driver.find_element(
            *self.message_field
        ).get_property("value")

    def select_blanket(self):
        if not self.is_blanket_selected():
            WebDriverWait(self.driver, 20).until(
                expected_conditions.element_to_be_clickable(
                    self.blanket_switch
                )
            ).click()

    def is_blanket_selected(self):
        return self.driver.find_element(
            *self.blanket_checkbox
        ).is_selected()

    def add_two_ice_creams(self):
        wait = WebDriverWait(self.driver, 20)

        for expected_count in range(self.get_ice_cream_count() + 1, 3):
            wait.until(
                expected_conditions.element_to_be_clickable(
                    self.ice_cream_plus
                )
            ).click()

            wait.until(
                lambda driver: self.get_ice_cream_count() == expected_count
            )

    def get_ice_cream_count(self):
        return int(
            self.driver.find_element(*self.ice_cream_count).text
        )

    def book_taxi(self):
        WebDriverWait(self.driver, 20).until(
            expected_conditions.element_to_be_clickable(
                self.book_taxi_button
            )
        ).click()

    def wait_for_taxi_search(self):
        WebDriverWait(self.driver, 20).until(
            expected_conditions.text_to_be_present_in_element(
                self.search_taxi_title,
                "Buscar automóvil"
            )
        )
        return self.driver.find_element(
            *self.search_taxi_title
        ).text
