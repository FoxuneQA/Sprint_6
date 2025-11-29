import pytest
import allure

from pages.order_page import YaScooterOrderPage
from utils.test_data import YaScooterOrderPageData as data
from utils.urls import Urls


@allure.epic("Создание заказа")
class TestYaScooterOrderPage:

    @allure.title("Некорректное имя → отображается ошибка")
    def test_incorrect_first_name(self, driver):
        page = YaScooterOrderPage(driver)

        page.open_order_page_from_header()
        page.input_first_name("Вqw")
        page.go_next()

        assert page.is_first_name_error()

    @allure.title("Некорректная фамилия → отображается ошибка")
    def test_incorrect_last_name(self, driver):
        page = YaScooterOrderPage(driver)

        page.open_order_page_from_header()
        page.input_last_name("Вqw")
        page.go_next()

        assert page.is_last_name_error()

    @allure.title("Некорректный адрес → отображается ошибка")
    def test_incorrect_address(self, driver):
        page = YaScooterOrderPage(driver)

        page.open_order_page_from_header()
        page.input_address("Вqw")
        page.go_next()

        assert page.is_address_error()

    @allure.title("Пустое поле метро → отображается ошибка")
    def test_empty_subway(self, driver):
        page = YaScooterOrderPage(driver)

        page.open_order_page_from_header()
        page.go_next()

        assert page.is_subway_error()

    @allure.title("Некорректный номер телефона → отображается ошибка")
    def test_incorrect_telephone(self, driver):
        page = YaScooterOrderPage(driver)

        page.open_order_page_from_header()
        page.input_telephone_number("123qwe")
        page.go_next()

        assert page.is_telephone_error()

    @allure.title("Корректные данные → переход к этапу аренды")
    def test_correct_user_data_go_to_rent(self, driver):
        page = YaScooterOrderPage(driver)

        page.open_order_page_from_header()
        page.fill_user_data(data.data_sets["data_set1"])
        page.go_next()

        assert page.is_order_step_open()

    @allure.title("Корректные данные → успешное создание заказа (через верхнюю кнопку)")
    @pytest.mark.parametrize("ds", ["data_set1", "data_set2"])
    def test_correct_order_from_header(self, driver, ds):
        page = YaScooterOrderPage(driver)

        page.open_order_page_from_header()
        page.fill_user_data(data.data_sets[ds])
        page.go_next()
        page.fill_rent_data(data.data_sets[ds])
        page.click_order()
        page.click_accept_order()

        assert page.is_order_completed()

    @allure.title("Корректные данные → успешное создание заказа (через нижнюю кнопку)")
    @pytest.mark.parametrize("ds", ["data_set1", "data_set2"])
    def test_correct_order_from_middle(self, driver, ds):
        page = YaScooterOrderPage(driver)

        page.open_order_page_from_middle()
        page.fill_user_data(data.data_sets[ds])
        page.go_next()
        page.fill_rent_data(data.data_sets[ds])
        page.click_order()
        page.click_accept_order()

        assert page.is_order_completed()

    @allure.title(
        "Полный путь → переход на страницу статуса заказа (через верхнюю кнопку)"
    )
    @pytest.mark.parametrize("ds", ["data_set1", "data_set2"])
    def test_full_flow_go_to_status_from_header(self, driver, ds):
        page = YaScooterOrderPage(driver)

        page.open_order_page_from_header()
        page.fill_user_data(data.data_sets[ds])
        page.go_next()
        page.fill_rent_data(data.data_sets[ds])
        page.click_order()
        page.click_accept_order()

        order_number = page.get_order_number()

        page.click_go_to_status()
        current = page.current_url()

        assert Urls.ORDER_STATUS_PAGE in current
        assert order_number in current

    @allure.title(
        "Полный путь → переход на страницу статуса заказа (через нижнюю кнопку)"
    )
    @pytest.mark.parametrize("ds", ["data_set1", "data_set2"])
    def test_full_flow_go_to_status_from_middle(self, driver, ds):
        page = YaScooterOrderPage(driver)

        page.open_order_page_from_middle()
        page.fill_user_data(data.data_sets[ds])
        page.go_next()
        page.fill_rent_data(data.data_sets[ds])
        page.click_order()
        page.click_accept_order()

        order_number = page.get_order_number()

        page.click_go_to_status()
        current = page.current_url()

        assert Urls.ORDER_STATUS_PAGE in current
        assert order_number in current