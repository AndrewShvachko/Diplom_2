import pytest
import requests
import allure
from data.urls import URLs
from data.data import DataHelper, ResponseMessages



@allure.suite("Тесты API Stellar Burgers")
@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth_and_ingredients(self, auth_token, ingredients_data):
         with allure.step("Подготавливаем данные заказа"):
              payload = {
                "ingredients": ingredients_data
            }
              headers = {'Authorization': auth_token}
         with allure.step("Создаем заказ с авторизацией"): 
              response = requests.post(
                URLs.BASE_URL + URLs.ORDERS, 
                json=payload, 
                headers=headers
            )
         with allure.step("Проверяем успешное создание заказа"):
              assert response.status_code == 200
              assert response.json()["success"] == True
              assert "name" in response.json()
              assert "order" in response.json()
              assert "number" in response.json()["order"]


    @allure.title("Создание заказа без авторизации")    
    def test_create_order_without_auth(self, ingredients_data):
         with allure.step("Подготавливаем данные заказа"):
              payload = {
                "ingredients": ingredients_data
            }
         with allure.step("Пытаемся создать заказ без авторизации"):
              response = requests.post(URLs.BASE_URL + URLs.ORDERS, json=payload)

         # В требованиях написано: Только авторизованные пользователи могут делать заказ 
         with allure.step("Проверяем что заказ НЕ создается без авторизации"):
              assert response.status_code == 401, f"Expected 401, but got {response.status_code}. API allows unauthorized orders!"              
              assert response.json()["success"] == False
              assert response.json()["message"] == ResponseMessages.UNAUTHORIZED
              


    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, auth_token):
         with allure.step("Пытаемся создать заказ без ингредиентов"):
              payload = {
                "ingredients": []
            }
              headers = {'Authorization': auth_token}
              response = requests.post(
                URLs.BASE_URL + URLs.ORDERS, 
                json=payload, 
                headers=headers
            )
         with allure.step("Проверяем ошибку валидации"):
              assert response.status_code == 400
              assert response.json()["success"] == False
              assert response.json()["message"] == ResponseMessages.INGREDIENTS_REQUIRED


    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_with_invalid_ingredients(self, auth_token, invalid_ingredients_data):
         with allure.step("Пытаемся создать заказ с невалидными ингредиентами"):
              payload = {
                "ingredients": invalid_ingredients_data
            }
              headers = {'Authorization': auth_token}
              response = requests.post(
                URLs.BASE_URL + URLs.ORDERS, 
                json=payload, 
                headers=headers
            )
         with allure.step("Проверяем ошибку сервера"):
              assert response.status_code == 500

    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self, auth_token):
         with allure.step("Создаем заказ с реальными ингредиентами"):
              payload = {
                "ingredients": DataHelper.get_valid_ingredients()
            }
              headers = {'Authorization': auth_token}
              response = requests.post(
                URLs.BASE_URL + URLs.ORDERS, 
                json=payload, 
                headers=headers
            )
         with allure.step("Проверяем успешное создание"): 
              assert response.status_code == 200
              assert response.json()["success"] == True
              
                 
           