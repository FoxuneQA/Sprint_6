import allure

from pages.base_page import BasePage
from utils.locators import YaScooterHomePageLocator as Locators


class YaScooterHomePage(BasePage):

    @allure.step("Принять куки")
    def click_cookie_accept(self):
        try:
            self.click(Locators.COOKIE)
        except Exception:
            # если баннера нет — просто идём дальше
            pass

    @allure.step("Нажать на верхнюю кнопку 'Заказать'")
    def click_top_order_button(self):
        self.click(Locators.TOP_ORDER_BUTTON)

    @allure.step("Нажать на нижнюю кнопку 'Заказать'")
    def click_bottom_order_button(self):
        self.click(Locators.BOTTOM_ORDER_BUTTON)

    @allure.step("Клик по логотипу Яндекс")
    def click_yandex_button(self):
        self.click(Locators.YANDEX_SITE_BUTTON)

    @allure.step("Клик по вопросу FAQ")
    def click_faq_question(self, index):
        elems = self.find_elements(Locators.FAQ_BUTTONS)
        elem = elems[index]
        self.scroll_to(elem)
        self.wait_visibility(elem)
        self.js_click(elem)

    @allure.step("Получить текст ответа FAQ")
    def get_faq_answer(self, index):
        elems = self.find_elements(Locators.FAQ_ANSWERS)
        return elems[index].get_attribute("textContent").strip()

    @allure.step("Проверка редиректа на Яндекс")
    def is_redirect_to_yandex(self):
        url = self.current_url()
        return (
            "dzen.ru" in url
            or "ya.ru" in url
            or "yandex.ru" in url
        )