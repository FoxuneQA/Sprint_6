import re
import allure

from pages.base_page import BasePage
from pages.home_page import YaScooterHomePage
from utils.locators import YaScooterOrderPageLocator as Locators


class YaScooterOrderPage(BasePage):

    @allure.step("Открыть страницу заказа через верхнюю кнопку 'Заказать'")
    def open_order_page_from_header(self):
        home = YaScooterHomePage(self.driver)
        home.go_to_site()
        home.click_cookie_accept()
        home.click_top_order_button()

    @allure.step("Открыть страницу заказа через нижнюю кнопку 'Заказать'")
    def open_order_page_from_middle(self):
        home = YaScooterHomePage(self.driver)
        home.go_to_site()
        home.click_cookie_accept()
        home.click_bottom_order_button()

    @allure.step("Имя: ввод")
    def input_first_name(self, value):
        self.input_text(Locators.FIRST_NAME_INPUT, value)

    @allure.step("Фамилия: ввод")
    def input_last_name(self, value):
        self.input_text(Locators.LAST_NAME_INPUT, value)

    @allure.step("Адрес: ввод")
    def input_address(self, value):
        self.input_text(Locators.ADDRESS_INPUT, value)

    @allure.step("Выбор метро")
    def choose_subway(self, name):
        self.click(Locators.SUBWAY_FIELD)
        self.click(Locators.SUBWAY_HINT_BUTTON(name))

    @allure.step("Телефон: ввод")
    def input_telephone_number(self, value):
        self.input_text(Locators.TELEPHONE_NUMBER_FIELD, value)

    @allure.step("Переход далее")
    def go_next(self):
        self.click(Locators.NEXT_BUTTON)

    @allure.step("Дата: ввод")
    def input_date(self, value):
        self.input_text(Locators.DATE_FIELD, value)

    @allure.step("Выбор срока аренды")
    def choose_rental_period(self, index):
        self.click(Locators.RENTAL_PERIOD_FIELD)
        self.find_elements(Locators.RENTAL_PERIOD_LIST)[index].click()

    @allure.step("Выбор цвета")
    def choose_color(self, index):
        self.find_elements(Locators.COLOR_CHECKBOXES)[index].click()

    @allure.step("Комментарий")
    def input_comment(self, value):
        self.input_text(Locators.COMMENT_FOR_COURIER_FIELD, value)

    @allure.step("Заказать")
    def click_order(self):
        self.click(Locators.ORDER_BUTTON)

    @allure.step("Подтвердить заказ")
    def click_accept_order(self):
        self.click(Locators.ACCEPT_ORDER_BUTTON)

    @allure.step("Заполнить данные пользователя")
    def fill_user_data(self, dataset: dict):
        self.input_first_name(dataset["first_name"])
        self.input_last_name(dataset["last_name"])
        self.input_address(dataset["address"])
        self.choose_subway(dataset["subway_name"])
        self.input_telephone_number(dataset["telepthone_number"])

    @allure.step("Заполнить данные аренды")
    def fill_rent_data(self, dataset: dict):
        self.input_date(dataset["date"])
        self.choose_rental_period(dataset["rental_period"])
        for color_index in dataset["color"]:
            self.choose_color(color_index)
        self.input_comment(dataset["comment_for_courier"])

    @allure.step("Проверка, что открыт шаг аренды")
    def is_order_step_open(self):
        return self.find_element(Locators.ORDER_BUTTON).is_displayed()

    @allure.step("Получить номер заказа")
    def get_order_number(self):
        text = self.find_element(Locators.ORDER_COMPLETED_INFO).text
        return "".join(re.findall(r"\d+", text))

    @allure.step("Перейти к статусу заказа")
    def click_go_to_status(self):
        self.click(Locators.SHOW_STATUS_BUTTON)

    @allure.step("Проверка, что заказ успешно создан")
    def is_order_completed(self):
        return self.find_element(Locators.ORDER_COMPLETED_INFO).is_displayed()

    @allure.step("Проверка ошибки в поле 'Имя'")
    def is_first_name_error(self):
        return self.find_element(
            Locators.INCORRECT_FIRST_NAME_MESSAGE
        ).is_displayed()

    @allure.step("Проверка ошибки в поле 'Фамилия'")
    def is_last_name_error(self):
        return self.find_element(
            Locators.INCORRECT_LAST_NAME_MESSAGE
        ).is_displayed()

    @allure.step("Проверка ошибки в поле 'Адрес'")
    def is_address_error(self):
        return self.find_element(
            Locators.INCORRECT_ADDRESS_MESSAGE
        ).is_displayed()

    @allure.step("Проверка ошибки в поле 'Метро'")
    def is_subway_error(self):
        return self.find_element(
            Locators.INCORRECT_SUBWAY_MESSAGE
        ).is_displayed()

    @allure.step("Проверка ошибки в поле 'Телефон'")
    def is_telephone_error(self):
        return self.find_element(
            Locators.INCORRECT_TELEPHONE_NUMBER_MESSAGE
        ).is_displayed()