from selenium.webdriver.common.by import By
import time
import random
import string


class Locators:
    # Поля регистрации
    EMAIL_FIELD = (By.CSS_SELECTOR, "div.popUp_inputColumn__RgD8n input[name='email']")
    PASSWORD_FIELD = (By.CSS_SELECTOR, "div.popUp_inputColumn__RgD8n input[name='password']")
    REPEAT_PASSWORD_FIELD = (By.CSS_SELECTOR, "div.popUp_inputColumn__RgD8n input[name='submitPassword']")
    # Размещение объявления
    POST_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")
    TITLE_INPUT = {"locator": (By.CSS_SELECTOR, "input[name='name']"), "value": "Машина_" + str(random.randint(1000, 9999))}
    DESCRIPTION_INPUT = {"locator": (By.CSS_SELECTOR, "textarea[name='description']"), "value": "Описание_" + str(random.randint(1000, 9999))}
    PRICE_INPUT = {"locator": (By.CSS_SELECTOR, "input[name='price']"), "value": str(random.randint(10000, 100000))}
    CATEGORY_ARROW_BUTTON = (By.CSS_SELECTOR, "input[name='category'] + button")
    CATEGORY_OPTION_AUTO = (By.XPATH, "//span[text()='Авто']/..")
    CITY_ARROW_BUTTON = (By.CSS_SELECTOR, "input[name='city'] + button")
    CITY_OPTION_MOSCOW = (By.XPATH, "//span[text()='Москва']/..")
    CONDITION_NEW_LABEL = (By.XPATH, "//label[text()='Новый']")
    PUBLISH_BUTTON = (By.XPATH, "//button[text()='Опубликовать']")
    # Профиль пользователя
    PROFILE_AVATAR = (By.CSS_SELECTOR,"button.circleSmall")
    PROFILE_NAME = (By.CSS_SELECTOR,"h3.profileText.name")
    PROFILE_BLOCK = (By.CSS_SELECTOR,"div.header_flexRow__Xdqv1")
    PROFILE_HEADER = (By.CSS_SELECTOR, "div.header_flexRow__Xdqv1")
    MY_ADS_BLOCK = (By.CSS_SELECTOR, "div.profilePage_listningBlock__Fi6E5")
    MY_ADS_TITLE = (By.CSS_SELECTOR, "div.profilePage_listningBlock__Fi6E5 div.card div.about h2.h2")
    USER_AD_TITLES = (By.CSS_SELECTOR, "div.about h2.h2")
    PROFILE_ADS_BLOCK = (By.CSS_SELECTOR, "div.profilePage_listningBlock__Fi6E5")
    USER_AD_PAGINATION = (By.CSS_SELECTOR, "div.pagination_shell__c6Llq")
    USER_AD_NEXT_BUTTON = (By.CSS_SELECTOR, "button.arrowButton--right")
    # Кнопки
    LOGIN_AND_REG_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")
    SUBMIT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")
    LOGIN_BUTTON = (By.XPATH,"//button[text()='Войти']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выйти']")
     # Кнопка и модальное окно размещения объявления
    POST_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")
    POST_AD_POPUP_TITLE = (By.CSS_SELECTOR, "div.popUp_titleRow__M7tGg h1.h1")
    POST_AD_POPUP_CLOSE = (By.CSS_SELECTOR, "div.popUp_titleRow__M7tGg button.popUp_XBtn__uEWoB")
    # Ошибки при регистрации
    EMAIL_ERROR_DIV = (By.XPATH, "//input[@name='email']/parent::div[contains(@class, 'input_inputError')]")
    PASSWORD_ERROR_DIV = (By.XPATH, "//input[@name='password']/parent::div[contains(@class, 'input_inputError')]")
    REPEAT_PASSWORD_ERROR_DIV = (By.XPATH, "//input[@name='submitPassword']/parent::div[contains(@class, 'input_inputError')]")
    EMAIL_ERROR_TEXT = (By.XPATH, "//input[@name='email']/ancestor::div[@class='popUp_inputColumn__RgD8n']//span[contains(@class,'input_span')]")
    # Генерация данных
    @staticmethod
    def generate_email():
        timestamp = int(time.time())
        return f"test_{timestamp}@example.com"
    @staticmethod
    def generate_password(length=10):
        letters = string.ascii_letters
        digits = string.digits
        return ''.join(random.choice(letters + digits) for _ in range(length))
    # Валидные данные
    VALID_EMAIL = "zhalybin_28@mail.ru"
    VALID_PASSWORD = "123456"
    # URL
    URL = "https://qa-desk.stand.praktikum-services.ru/"
    URL_LOGIN = "https://qa-desk.stand.praktikum-services.ru/login"