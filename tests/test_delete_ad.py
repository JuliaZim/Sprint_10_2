import requests
import allure
from data import urls, response_text


class TestDeleteAd:
    @allure.title("Проверка удаления объявления")
    @allure.description(f"Проверка апи удаления объявления: {urls.delete_ad_url}")
    @allure.feature("Удаление объявления")
    def test_delete_ad(self, create_ad):
        with allure.step("Cоздаем пользователя, логинимся и создаем объявление"):
            ad_data, response_login, response_ad  = create_ad
        access_token = response_login.json()["token"]["access_token"]
        ad_id = response_ad.json()["id"]
        headers = {
        "Authorization": f"Bearer {access_token}",
        }
        with allure.step("Отправляем запрос на удаление созданного объявления"):
            response_del = requests.delete(f"{urls.delete_ad_url}{ad_id}", headers=headers)
        
        assert response_del.status_code == 200
        response_value = response_del.json()
        assert response_value["message"] == response_text.succes_delete_ad_response_message
         