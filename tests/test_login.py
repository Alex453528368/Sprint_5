from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators

class TestLoginUser:

    def test_login_user(self, driver):
        wait = WebDriverWait(driver, 10)

        # Главная страница
        driver.get(Locators.URL)

        # Вход и регистрация
        wait.until(EC.element_to_be_clickable(Locators.LOGIN_AND_REG_BUTTON)).click()

        # Заполнение полей
        wait.until(EC.visibility_of_element_located(Locators.EMAIL_FIELD)).send_keys(Locators.VALID_EMAIL)
        wait.until(EC.visibility_of_element_located(Locators.PASSWORD_FIELD)).send_keys(Locators.VALID_PASSWORD)

        # Войти
        wait.until(EC.element_to_be_clickable(Locators.LOGIN_BUTTON)).click()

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
