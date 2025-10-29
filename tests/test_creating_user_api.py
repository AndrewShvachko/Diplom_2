import pytest
import requests
import allure
from data.urls import URLs
from data.data import DataHelper, ResponseMessages


@allure.suite("Тесты API Stellar Burgers")
@allure.feature("Создание пользователя")
class TestCreateUser:
    @allure.title("Создание уникального пользователя")
    def test_create_unique_user_success(self):
        with allure.step("Подготавливаем данные для нового пользователя"):
            payload = {
                "email": DataHelper.generate_email(),
                "password": DataHelper.generate_password(),
                "name": DataHelper.generate_name()
            }
        with allure.step("Отправляем запрос на создание пользователя"):
            response = requests.post(URLs.BASE_URL + URLs.USER_REGISTER, json=payload)

        with allure.step("Проверяем успешное создание"):
            assert response.status_code == 200
            assert "accessToken" in response.json()
            assert "refreshToken" in response.json()
            assert "user" in response.json()

        with allure.step("Удаляем созданного пользователя"):
            access_token = response.json().get('accessToken')
            if access_token:
                headers = {'Authorization': f'Bearer {access_token}'}
                requests.delete(URLs.BASE_URL + URLs.USER_INFO, headers=headers)

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user_fails(self, user_data):
        email, password, name, _ = user_data
        with allure.step("Пытаемся создать пользователя с теми же данными"):
            payload = {
                "email": email,
                "password": password, 
                "name": name
            }
            response = requests.post(URLs.BASE_URL + URLs.USER_REGISTER, json=payload)
        with allure.step("Проверяем ошибку дубликата"):
            assert response.status_code == 403
            assert response.json()["success"] == False
            assert response.json()["message"] == ResponseMessages.USER_EXISTS


    @allure.title("Создание пользователя без обязательных полей")
    @pytest.mark.parametrize("missing_field,field_name", [
        ({"password": "password123", "name": "TestUser"}, "email"),
        ({"email": "test@example.com", "name": "TestUser"}, "password"), 
        ({"email": "test@example.com", "password": "password123"}, "name")
    ])
    def test_create_user_missing_required_field(self, missing_field, field_name):
        with allure.step(f"Пытаемся создать пользователя без {field_name}"):
            response = requests.post(URLs.BASE_URL + URLs.USER_REGISTER, json=missing_field)
        with allure.step("Проверяем ошибку валидации"):
            assert response.status_code == 403
            assert response.json()["success"] == False
            assert response.json()["message"] == ResponseMessages.REQUIRED_FIELDS
            
                                                     