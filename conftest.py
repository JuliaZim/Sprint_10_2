import pytest
import requests
import allure
from faker import Faker
from data import urls, data

@pytest.fixture(scope="function")
def fake():
    return Faker()


@pytest.fixture(scope="function")
def email_data(fake):
    return fake.email()


@pytest.fixture(scope="function")
def password_data(fake):
    return  fake.password()

@allure.step("Создание пользователя.")
@pytest.fixture(scope="function")
def create_user(fake):
    attempts = 0
    email = password = name = None
    create_response = None
    status_code = None
    token = None

    while attempts < 5:
        try:
            # Генерируем случайные данные
            email = fake.email()
            password = fake.password()
            

            # Создаём пользователя
            payload = {"email": email, "password": password, "submitPassword": password}
            resp = requests.post(urls.signup_url, data=payload)

            status_code = resp.status_code
            if status_code == 201:
                create_response = resp.json()
                break
            else:
                print(
                    f"Пользователь уже существует ({status_code}). Повторная попытка..."
                )
                attempts += 1

        except Exception as e:
            print(f"Произошла ошибка при создании пользователя: {e}")
            attempts += 1

    if not create_response or status_code != 201:
        pytest.fail("Не удалось создать пользователя после 5 попыток.")

    # отдаём данные тесту
    yield email, password, create_response, status_code

@allure.step("Логин полльзователя")
@pytest.fixture(scope="function")
def create_and_login_user(fake, create_user):
    email, password, create_response, status_code = create_user
    payload = {"email": email, "password": password}
    response = requests.post(urls.sigin_url, data=payload)

    # отдаём данные тесту
    yield email, password, response
    
@allure.step("Создание объявления")
@pytest.fixture(scope="function")
def create_ad(create_and_login_user):
    email, password, response_login = create_and_login_user
    access_token = response_login.json()["token"]["access_token"]
    ad_data = data.make_ad_data()
    encoder, f = data.make_ad_encoder(ad_data)
    headers = {
        "Content-Type": encoder.content_type,
        "Authorization": f"Bearer {access_token}",
    }

    response_ad = requests.post(urls.create_ad_url, data=encoder, headers=headers)
    yield ad_data, response_login, response_ad 