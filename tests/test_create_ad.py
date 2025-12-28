from locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestCreateAd:

    def test_create_ad_unauthorized(self, driver):
        wait = WebDriverWait(driver, 10)

        # Главная страница
        driver.get(Locators.URL)

        # Клик «Разместить объявление»
        wait.until(EC.element_to_be_clickable(Locators.POST_AD_BUTTON)).click()

        # Модальное окно авторизации
        modal_title = wait.until(
            EC.visibility_of_element_located(Locators.POST_AD_POPUP_TITLE)
        )

        assert modal_title.is_displayed()
        assert modal_title.text == "Чтобы разместить объявление, авторизуйтесь"

    def test_create_ad_authorized(self, driver):
        wait = WebDriverWait(driver, 10)

        # Главная страница
        driver.get(Locators.URL)

        # Авторизация
        wait.until(EC.element_to_be_clickable(Locators.LOGIN_AND_REG_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(Locators.EMAIL_FIELD)).send_keys(Locators.VALID_EMAIL)
        wait.until(EC.visibility_of_element_located(Locators.PASSWORD_FIELD)).send_keys(Locators.VALID_PASSWORD)
        wait.until(EC.element_to_be_clickable(Locators.LOGIN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(Locators.PROFILE_AVATAR))

        # Разместить объявление
        wait.until(EC.element_to_be_clickable(Locators.POST_AD_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(Locators.TITLE_INPUT["locator"])).send_keys(Locators.TITLE_INPUT["value"])
        wait.until(EC.visibility_of_element_located(Locators.DESCRIPTION_INPUT["locator"])).send_keys(Locators.DESCRIPTION_INPUT["value"])
        wait.until(EC.visibility_of_element_located(Locators.PRICE_INPUT["locator"])).send_keys(Locators.PRICE_INPUT["value"])

        # Категория
        wait.until(EC.element_to_be_clickable(Locators.CATEGORY_ARROW_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(Locators.CATEGORY_OPTION_AUTO)).click()

        # Город
        wait.until(EC.element_to_be_clickable(Locators.CITY_ARROW_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(Locators.CITY_OPTION_MOSCOW)).click()

        # Состояние товара
        wait.until(EC.element_to_be_clickable(Locators.CONDITION_NEW_LABEL)).click()

        # Публикация
        wait.until(EC.element_to_be_clickable(Locators.PUBLISH_BUTTON)).click()
        wait.until(EC.invisibility_of_element_located(Locators.PUBLISH_BUTTON))

        # Профиль
        wait.until(EC.element_to_be_clickable(Locators.PROFILE_AVATAR)).click()
        wait.until(EC.presence_of_element_located(Locators.USER_AD_PAGINATION))

        # Последняя страница объявлений
        while True:
            next_button = wait.until(EC.presence_of_element_located(Locators.USER_AD_NEXT_BUTTON))
            if next_button.get_attribute("disabled"):
                break
            next_button.click()
            wait.until(EC.presence_of_all_elements_located(Locators.USER_AD_TITLES))

        # Проверка объявления
        wait.until(lambda d: any(Locators.TITLE_INPUT["value"] in ad.text
            for ad in d.find_elements(*Locators.USER_AD_TITLES)
        ))
