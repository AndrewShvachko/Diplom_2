import pytest
import requests
import allure
from data.urls import URLs
from data.data import ResponseMessages



@allure.feature("Логин пользователя")
class TestLoginUser:
    @allure.title("Успешный логин под существующим пользователем")
    def test_login_existing_user_success(self, user_data):
        email, password, name, _ = user_data
        with allure.step("Выполняем логин пользователя"):
            payload = {
                "email": email,
                "password": password
            }
            response = requests.post(URLs.BASE_URL + URLs.USER_LOGIN, json=payload)

        with allure.step("Проверяем успешную авторизацию"):
            assert response.status_code == 200
            assert "accessToken" in response.json()
            assert "user" in response.json()
            assert response.json()["user"]["email"] == email
            assert response.json()["user"]["name"] == name


    @allure.title("Логин с неверным логином и паролем")
    def test_login_with_invalid_email_and_password_fails(self):
        with allure.step("Пытаемся залогиниться с неверными данными"):
            payload = {
                "email": "wrong@example.com", 
                "password": "wrongpassword"
            }
            response = requests.post(URLs.BASE_URL + URLs.USER_LOGIN, json=payload)
        with allure.step("Проверяем ошибку авторизации"):
            assert response.status_code == 401
            assert response.json()["success"] == False
            assert response.json()["message"] == ResponseMessages.INVALID_CREDENTIALS

    @allure.title("Логин без обязательных полей")
    @pytest.mark.parametrize("payload,missing_field", [
        ({"password": "password123"}, "email"),
        ({"email": "test@example.com"}, "пароля"),
    ], ids=["without_email", "without_password"])
    
    def test_login_without_required_fields_fails(self, payload, missing_field):
        with allure.step(f"Пытаемся залогиниться без {missing_field}"):
            response = requests.post(URLs.BASE_URL + URLs.USER_LOGIN, json=payload)
        with allure.step("Проверяем ошибку валидации"):
            assert response.status_code == 401
            assert response.json()["success"] == False
            assert response.json()["message"] == ResponseMessages.INVALID_CREDENTIALS    


                             
                            