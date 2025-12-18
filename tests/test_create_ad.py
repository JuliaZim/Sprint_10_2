import allure
from data import urls

class TestCreateAd:
    @allure.title("Проверка создания объявления")
    @allure.description(f"Проверка апи создания объявления: {urls.create_ad_url}")
    @allure.feature("Создание объявления")
    def test_create_ad(self, create_ad):
        with allure.step("Создаем пользователя, авторизуемся и создаем объявление"):
            ad_data, response_login, response_ad  = create_ad
        response_value = response_ad.json()
        assert response_ad.status_code == 201
        assert response_value['id'] != None
        assert response_value['name'] == ad_data["name"]
        assert response_value['price'] == int(ad_data["price"])
        assert response_value['category'] == ad_data["category"]
        assert response_value['condition'] == ad_data["condition"]
        assert response_value['city'] == ad_data["city"]
        assert response_value['description'] == ad_data["description"]
        assert response_value['owner'] == response_login.json()["user"]["id"]
        
    