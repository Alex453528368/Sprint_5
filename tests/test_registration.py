from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators

class TestRegistration:

    def test_success_registration(self, driver):
        wait = WebDriverWait(driver, 10)

        # Страница войти
        driver.get(Locators.URL_LOGIN)

        # Кликаем "Нет аккаунта"
        wait.until(EC.element_to_be_clickable(Locators.NO_ACCOUNT_BUTTON)).click()

        # Ждём загрузку формы регистрации
        wait.until(EC.visibility_of_element_located(Locators.EMAIL_FIELD))

        # Генерируем email и пароль
        email = Locators.generate_email()
        password = Locators.generate_password()

        # Вводим email
        wait.until(EC.element_to_be_clickable(Locators.EMAIL_FIELD)).send_keys(email)

        # Вводим пароль
        wait.until(EC.element_to_be_clickable(Locators.PASSWORD_FIELD)).send_keys(password)

        # Повторяем пароль
        wait.until(EC.element_to_be_clickable(Locators.REPEAT_PASSWORD_FIELD)).send_keys(password)

        # Нажимаем "Создать аккаунт"
        wait.until(EC.element_to_be_clickable(Locators.SUBMIT_BUTTON)).click()

        # Ждём имя пользователя
        profile_name = wait.until(EC.visibility_of_element_located(Locators.PROFILE_NAME))
        profile_avatar = wait.until(EC.visibility_of_element_located(Locators.PROFILE_AVATAR))
        logout_button = wait.until(EC.visibility_of_element_located(Locators.LOGOUT_BUTTON))
        create_ad_button = wait.until(EC.visibility_of_element_located(Locators.POST_AD_BUTTON))

        # Проверки
        assert profile_avatar.is_displayed(), "Аватар пользователя не отображается"
        assert profile_name.text == "User.", "Имя пользователя отображается некорректно"
        assert logout_button.is_displayed(), "Кнопка «Выйти» не отображается"
        assert create_ad_button.is_displayed(), "Кнопка «Разместить объявление» не отображается"

    def test_registration_invalid_email(self, driver):
        wait = WebDriverWait(driver, 10)

        # Страница войти
        driver.get(Locators.URL_LOGIN)

        # Кликаем "Нет аккаунта"
        wait.until(EC.element_to_be_clickable(Locators.NO_ACCOUNT_BUTTON)).click()

        # Ждём загрузку формы регистрации
        wait.until(EC.visibility_of_element_located(Locators.EMAIL_FIELD))

        # Вводим НЕвалидный email
        wait.until(EC.element_to_be_clickable(Locators.EMAIL_FIELD)).send_keys("invalid-email")

        # Нажимаем "Создать аккаунт"
        wait.until(EC.element_to_be_clickable(Locators.SUBMIT_BUTTON)).click()

        # Проверяем подсветку полей ошибкой
        email_div_class = wait.until(EC.visibility_of_element_located(Locators.EMAIL_ERROR_DIV)).get_attribute("class")
        password_div_class = wait.until(EC.visibility_of_element_located(Locators.PASSWORD_ERROR_DIV)).get_attribute("class")
        repeat_div_class = wait.until(EC.visibility_of_element_located(Locators.REPEAT_PASSWORD_ERROR_DIV)).get_attribute("class")

        # Проверяем текст ошибки Email
        email_error_text = wait.until(EC.visibility_of_element_located(Locators.EMAIL_ERROR_TEXT)).text

        # Ассерты
        assert "input_inputError" in email_div_class, "Поле Email не подсвечено красным"
        assert "input_inputError" in password_div_class, "Поле Пароль не подсвечено красным"
        assert "input_inputError" in repeat_div_class, "Поле Повторите пароль не подсвечено красным"
        assert email_error_text == "Ошибка", "Сообщение об ошибке Email не отображается"
    
    def test_registration_existing_user(self, driver):
        wait = WebDriverWait(driver, 10)

        # Создаём нового пользователя
        email = Locators.generate_email()
        password = Locators.generate_password()

        # Страница войти
        driver.get(Locators.URL_LOGIN)

        wait.until(EC.element_to_be_clickable(Locators.NO_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(Locators.EMAIL_FIELD))

        wait.until(EC.element_to_be_clickable(Locators.EMAIL_FIELD)).send_keys(email)
        wait.until(EC.element_to_be_clickable(Locators.PASSWORD_FIELD)).send_keys(password)
        wait.until(EC.element_to_be_clickable(Locators.REPEAT_PASSWORD_FIELD)).send_keys(password)
        wait.until(EC.element_to_be_clickable(Locators.SUBMIT_BUTTON)).click()

        # Ждём, пока новый пользователь окажется в профиле
        wait.until(EC.visibility_of_element_located(Locators.PROFILE_NAME))

        # Пытаемся создать пользователя с теми же данными
        driver.get(Locators.URL_LOGIN)

        wait.until(EC.element_to_be_clickable(Locators.NO_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(Locators.EMAIL_FIELD))
        wait.until(EC.element_to_be_clickable(Locators.EMAIL_FIELD)).send_keys(email)
        wait.until(EC.element_to_be_clickable(Locators.PASSWORD_FIELD)).send_keys(password)
        wait.until(EC.element_to_be_clickable(Locators.REPEAT_PASSWORD_FIELD)).send_keys(password)
        wait.until(EC.element_to_be_clickable(Locators.SUBMIT_BUTTON)).click()

        # Проверяем, что поля подсвечены ошибкой
        email_div_class = wait.until(EC.visibility_of_element_located(Locators.EMAIL_ERROR_DIV)).get_attribute("class")
        password_div_class = wait.until(EC.visibility_of_element_located(Locators.PASSWORD_ERROR_DIV)).get_attribute("class")
        repeat_div_class = wait.until(EC.visibility_of_element_located(Locators.REPEAT_PASSWORD_ERROR_DIV)).get_attribute("class")

        assert "input_inputError" in email_div_class, "Поле Email не подсвечено красным"
        assert "input_inputError" in password_div_class, "Поле Пароль не подсвечено красным"
        assert "input_inputError" in repeat_div_class, "Поле Повторите пароль не подсвечено красным"

        # Проверяем текст ошибки под Email
        email_error_text = wait.until(EC.visibility_of_element_located(Locators.EMAIL_ERROR_TEXT)).text
        assert email_error_text == "Ошибка", "Сообщение об ошибке Email не отображается"
