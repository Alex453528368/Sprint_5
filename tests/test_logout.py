from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators

class TestLogoutUser:

    def test_logout_user(self, driver):
        wait = WebDriverWait(driver, 10)

        # Главная
        driver.get(Locators.URL)

        # Вход
        wait.until(EC.element_to_be_clickable(Locators.LOGIN_AND_REG_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(Locators.EMAIL_FIELD)).send_keys(Locators.VALID_EMAIL)
        wait.until(EC.visibility_of_element_located(Locators.PASSWORD_FIELD)).send_keys(Locators.VALID_PASSWORD)
        wait.until(EC.element_to_be_clickable(Locators.LOGIN_BUTTON)).click()

        # Ждём имя пользователя
        wait.until(EC.visibility_of_element_located(Locators.PROFILE_NAME))

        # Выйти
        wait.until(EC.element_to_be_clickable(Locators.LOGOUT_BUTTON)).click()

        # Ждём, пока кнопка "Вход и регистрация" снова видна
        login_button = wait.until(EC.visibility_of_element_located(Locators.LOGIN_AND_REG_BUTTON))

        # Проверки отсутствия профиля
        profile_elements = driver.find_elements(*Locators.PROFILE_NAME)
        avatar_elements = driver.find_elements(*Locators.PROFILE_AVATAR)

        assert not profile_elements, "Имя пользователя всё ещё отображается после выхода"
        assert not avatar_elements, "Аватар пользователя всё ещё отображается после выхода"
        assert login_button.is_displayed(), "Кнопка «Вход и регистрация» не отображается после выхода"
