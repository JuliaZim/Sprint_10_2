import requests
import allure
from data import urls, response_text



class TestRegistration:
    @allure.title("Проверка регистрации пользователя")
    @allure.description(f"Проверка апи регистрации юзера: {urls.signup_url}")
    @allure.feature("Регистрация пользователя")
    def test_create_user_success(self, create_user):
        with allure.step("Отправляем запрос на создание пользователя"):
            email, password, create_response, status_code = create_user
        
        # Выполняем проверки
        assert status_code == 201
        assert create_response["access_token"]["access_token"] != None
        assert create_response["user"]["id"] != None
        assert create_response["user"]["email"] == email
        assert create_response["user"]["name"] == 'User'


    @allure.title("Проверка регистрации уже существующего пользователя")
    @allure.description(f"Проверка апи регистрации юзера: {urls.signup_url}")
    @allure.feature("Регистрация пользователя")
    def test_create_exist_user(self, create_user):
        with allure.step("Отправляем запрос на создание пользователя"):
            email, password, create_response, status_code = create_user
        payload = {"email": email, "password": password, "submitPassword": password}
        with allure.step("Отправляем запрос на повторное создание того же пользователя"):
            response = requests.post(urls.signup_url, data=payload)
        response_value = response.json()
        assert response.status_code == 400
        assert response_value["message"] == response_text.user_exist_response_message
