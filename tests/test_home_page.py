import pytest
import allure

from pages.home_page import YaScooterHomePage
from utils.urls import Urls
from utils.test_data import YaScooterHomePageFAQ


@allure.epic("Эпик: FAQ Домашняя страница")
@allure.suite("FAQ")
class TestYaScooterFAQPage:

    @allure.feature("FAQ аккордион")
    @allure.title("При нажатии на вопрос — показывается корректный ответ")
    @pytest.mark.parametrize(
        "question, answer, expected",
        [
            (0, 0, YaScooterHomePageFAQ.answer1),
            (1, 1, YaScooterHomePageFAQ.answer2),
            (2, 2, YaScooterHomePageFAQ.answer3),
            (3, 3, YaScooterHomePageFAQ.answer4),
            (4, 4, YaScooterHomePageFAQ.answer5),
            (5, 5, YaScooterHomePageFAQ.answer6),
            (6, 6, YaScooterHomePageFAQ.answer7),
            (7, 7, YaScooterHomePageFAQ.answer8),
        ],
    )
    def test_faq_click_question_show_answer(
        self, driver, question, answer, expected
    ):
        page = YaScooterHomePage(driver)

        page.go_to_site()
        page.click_cookie_accept()
        page.click_faq_question(question)

        answer_text = page.get_faq_answer(answer)

        assert answer_text == expected, "Текст ответа некорректен"


@allure.epic("Домашняя страница")
@allure.suite("Header & навигация")
class TestYaScooterHomePage:

    @allure.feature("Переход к форме заказа из header")
    @allure.title("Переход по верхней кнопке 'Заказать'")
    def test_click_top_order_button_show_order_page(self, driver):
        page = YaScooterHomePage(driver)

        page.go_to_site()
        page.click_cookie_accept()
        page.click_top_order_button()

        assert page.current_url() == Urls.ORDER_PAGE

    @allure.feature("Переход к форме заказа из блока 'Как это работает'")
    @allure.title("Переход по нижней кнопке 'Заказать'")
    def test_click_bottom_order_button_show_order_page(self, driver):
        page = YaScooterHomePage(driver)

        page.go_to_site()
        page.click_cookie_accept()
        page.click_bottom_order_button()

        assert page.current_url() == Urls.ORDER_PAGE

    @allure.feature("Редирект в Яндекс по логотипу")
    @allure.title("Редирект при клике на логотип ЯндексСамокат")
    def test_click_yandex_button_go_to_yandex(self, driver):
        page = YaScooterHomePage(driver)

        page.go_to_site()
        page.click_cookie_accept()
        page.click_yandex_button()

        page.switch_window(1)
        page.wait_url_until_not_about_blank()

        assert page.is_redirect_to_yandex()