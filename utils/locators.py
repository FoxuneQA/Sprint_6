from selenium.webdriver.common.by import By


class YaScooterHomePageLocator:
    COOKIE = [By.ID, "rcc-confirm-button"]

    TOP_ORDER_BUTTON = [
        By.XPATH,
        "//button[text()='Заказать' and ancestor::*[contains(@class,'Header')]]",
    ]

    BOTTOM_ORDER_BUTTON = [
        By.XPATH,
        "//*[text()='Как это работает']/following::button[text()='Заказать']",
    ]

    YANDEX_SITE_BUTTON = [By.XPATH, "//img[@alt='Yandex']/parent::a"]
    FAQ_BUTTONS = [By.CSS_SELECTOR, "div.accordion__button"]
    FAQ_ANSWERS = [By.CSS_SELECTOR, ".accordion__panel > p"]


class YaScooterOrderPageLocator:
    FIRST_NAME_INPUT = [By.XPATH, "//input[contains(@placeholder,'Имя')]"]
    INCORRECT_FIRST_NAME_MESSAGE = [
        By.XPATH,
        "//input[contains(@placeholder,'Имя')]/parent::div/div",
    ]

    LAST_NAME_INPUT = [By.XPATH, "//input[contains(@placeholder,'Фамилия')]"]
    INCORRECT_LAST_NAME_MESSAGE = [
        By.XPATH,
        "//input[contains(@placeholder,'Фамилия')]/parent::div/div",
    ]

    ADDRESS_INPUT = [By.XPATH, "//input[contains(@placeholder,'Адрес')]"]
    INCORRECT_ADDRESS_MESSAGE = [
        By.XPATH,
        "//input[contains(@placeholder,'Адрес')]/parent::div/div",
    ]

    SUBWAY_FIELD = [By.XPATH, "//input[contains(@placeholder,'метро')]"]
    INCORRECT_SUBWAY_MESSAGE = [By.XPATH, "//div[contains(@class,'Order_MetroError')]"]

    @staticmethod
    def SUBWAY_HINT_BUTTON(name):
        return [By.XPATH, f"//button/div[text()='{name}']/parent::button"]

    TELEPHONE_NUMBER_FIELD = [By.XPATH, "//input[contains(@placeholder,'Телефон')]"]
    INCORRECT_TELEPHONE_NUMBER_MESSAGE = [
        By.XPATH,
        "//input[contains(@placeholder,'Телефон')]/parent::div/div",
    ]

    NEXT_BUTTON = [By.XPATH, "//button[text()='Далее']"]
    DATE_FIELD = [By.XPATH, "//input[contains(@placeholder,'Когда')]"]

    RENTAL_PERIOD_FIELD = [By.CLASS_NAME, "Dropdown-arrow"]
    RENTAL_PERIOD_LIST = [By.CLASS_NAME, "Dropdown-option"]

    COLOR_CHECKBOXES = [
        By.XPATH,
        "//div[contains(text(),'Цвет')]/parent::div//input",
    ]

    COMMENT_FOR_COURIER_FIELD = [
        By.XPATH,
        "//input[contains(@placeholder,'Комментарий')]",
    ]

    ORDER_BUTTON = [
        By.XPATH,
        "//button[text()='Назад']/parent::div/button[text()='Заказать']",
    ]
    ACCEPT_ORDER_BUTTON = [By.XPATH, "//button[text()='Да']"]

    ORDER_COMPLETED_INFO = [
        By.XPATH,
        "//div[contains(text(),'Номер заказа')]",
    ]
    SHOW_STATUS_BUTTON = [By.XPATH, "//button[text()='Посмотреть статус']"]