import pytest
import allure
import requests
from data.urls import URLs
from data.data import DataHelper



@pytest.fixture
def user_data():
    with allure.step("Генерируем данные для нового пользователя"):
        email = DataHelper.generate_email()
        password = DataHelper.generate_password()
        name = DataHelper.generate_name()

        payload = {
            "email": email,
            "password": password,
            "name": name
        }
    with allure.step("Создаем пользователя в системе"):
        response = requests.post(URLs.BASE_URL + URLs.USER_REGISTER, json=payload)
        assert response.status_code == 200, "Не удалось создать пользователя"

    access_token = response.json().get('accessToken')

    with allure.step("Возвращаем данные пользователя для теста"):
        yield email, password, name, access_token

    with allure.step("Удаляем пользователя после теста"):
        if access_token:
            headers = {'Authorization': access_token}
            requests.delete(URLs.BASE_URL + URLs.USER_INFO, headers=headers)

@pytest.fixture
def auth_token(user_data):
    email, password, name, token = user_data
    return token


@pytest.fixture
def ingredients_data():
    with allure.step("Получаем список ингредиентов из API"):
        response = requests.get(URLs.BASE_URL + URLs.INGREDIENTS)
        assert response.status_code == 200, "Не удалось получить ингредиенты"
        assert response.json()["success"] == True, "API вернуло ошибку"

        ingredients = response.json().get('data', [])
        valid_ingredient_ids = [ingredient['_id'] for ingredient in ingredients[:2]]

        return valid_ingredient_ids
    
@pytest.fixture
def invalid_ingredients_data():
    return ["invalid_id_123", "wrong_hash_456"]
    

   