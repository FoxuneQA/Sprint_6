import allure
from utils.urls import Urls
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    @allure.step("Ожидание видимости элемента")
    def wait_visibility(self, target, time=10):
        # target может быть локатором (tuple/list) или WebElement
        if isinstance(target, (list, tuple)):
            return WebDriverWait(self.driver, time).until(
                EC.visibility_of_element_located(target)
            )
        return WebDriverWait(self.driver, time).until(EC.visibility_of(target))

    @allure.step("Поиск элемента")
    def find_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_element_located(locator)
        )

    @allure.step("Поиск нескольких элементов")
    def find_elements(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_all_elements_located(locator)
        )

    @allure.step("Клик по элементу")
    def click(self, locator, time=10):
        element = WebDriverWait(self.driver, time).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    @allure.step("Клик по элементу через JS")
    def js_click(self, element):
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Ввод текста")
    def input_text(self, locator, text):
        self.find_element(locator).send_keys(text)

    @allure.step("Открыть страницу")
    def go_to_site(self, url=None):
        if not url:
            url = Urls.MAIN_PAGE
        self.driver.get(url)

    @allure.step("Получить URL")
    def current_url(self):
        return self.driver.current_url

    @allure.step("Скролл до элемента")
    def scroll_to(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", element
        )

    @allure.step("Переключение на окно")
    def switch_window(self, index: int):
        self.driver.switch_to.window(self.driver.window_handles[index])

    @allure.step("Ожидание, пока URL перестанет содержать about:blank")
    def wait_url_until_not_about_blank(self):
        self.wait.until(lambda d: d.current_url != "about:blank")