import requests
import allure
from data import urls, data, response_text

class TestEditAd:
    @allure.title("Проверка успешного изменения объявления")
    @allure.description(f"Проверка апи изменения объявления: {urls.update_ad_url}")
    @allure.feature("Изменение объявления")
    def test_edit_ad(self, create_ad):
        with allure.step("Создаем пользователя, логинимся и создаем объявление"):
            ad_data, response_login, response_ad  = create_ad

        with allure.step("Получаем данные для изменения объявления"):
            access_token = response_login.json()["token"]["access_token"]
            ad_id = response_ad.json()["id"]
            ad_data = data.update_ad_data()
            encoder = data.update_ad_encoder(ad_data)
            headers = {
            "Content-Type": encoder.content_type,
            "Authorization": f"Bearer {access_token}",
            }
        
        with allure.step("Отправляем запрос на изменение объявления"):
            response_update = requests.patch(f"{urls.update_ad_url}{ad_id}", data=encoder, headers=headers)

        assert response_update.status_code == 200
        response_value = response_update.json()
        assert response_value['id'] != None
        assert response_value['name'] == ad_data["name"]
        assert response_value['price'] == int(ad_data["price"])
        assert response_value['category'] == ad_data["category"]
        assert response_value['condition'] == ad_data["condition"]
        assert response_value['city'] == ad_data["city"]
        assert response_value['description'] == ad_data["description"]
        assert response_value['owner'] == response_login.json()["user"]["id"]


    @allure.title("Проверка успешного изменения объявления другим пользователей")
    @allure.description(f"Проверка апи изменения объявления: {urls.update_ad_url}")
    @allure.feature("Изменение объявления")
    def test_edit_ad_other_user(self, create_ad, email_data,  password_data):
        #Создали объявление
        with allure.step("Создаем пользователя, логинимся и создаем объявление"):
            ad_data, response_login, response_ad  = create_ad

        with allure.step("Создаем второго пользователя"):
        #Создали второго юзера
            email = email_data
            password = password_data
            payload = {"email": email, "password": password, "submitPassword": password}
            resp = requests.post(urls.signup_url, data=payload)
        
        with allure.step("Получаем токен второго пользователя"):
            token = resp.json()['access_token']["access_token"]

        with allure.step("Получаем данные для редактирования объявления 1 юзера"):
        # Пробуем редактировать объявление
            ad_id = response_ad.json()["id"]
            ad_data = data.update_ad_data()
            encoder = data.update_ad_encoder(ad_data)
            headers = {
            "Content-Type": encoder.content_type,
            "Authorization": f"Bearer {token}",
            }

        with allure.step("Пытаемся обновить объявление первого юзера вторым юзером"):
            response_update = requests.patch(f"{urls.update_ad_url}{ad_id}", data=encoder, headers=headers)
        assert response_update.status_code == 401
        assert response_update.json()['message'] == response_text.update_ad_other_user_response_message




        
    
