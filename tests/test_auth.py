import requests
import allure
from data import urls



class TestLoginUser:
    @allure.title("Проверка успешного логина")
    @allure.description(f"Проверка апи логина юзера: {urls.sigin_url}")
    @allure.feature("Проверка логина")
    def test_login_user_success(self, create_user):
        email, password, create_response, status_code = create_user

        with allure.step("Отправляем запрос на логин пользователя"):
            # Выполняем логин пользоваателя
            payload = {"email": email, "password": password}
            response = requests.post(urls.sigin_url, data=payload)
            response_value = response.json()
        # Выполняем проверки
        assert response.status_code == 201
        assert response_value["token"]["access_token"] != None
        assert response_value["user"]["id"] == create_response["user"]["id"]
        assert response_value["user"]["email"] == create_response["user"]["email"]
        assert response_value["user"]["name"] == create_response["user"]["name"]
        assert response_value["user"]["avatar"] == None
        assert response_value["user"]["admin"] == False
