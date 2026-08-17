import allure
from api_methods import ApiUser
from helpers import Helpers
from data import Credential


class TestCreateUser:
    @allure.title('Создать уникального пользователя')
    def test_create_new_user(self):
        email = Helpers.generate_random_email(10)
        password = Helpers.generate_random_string(10)
        name = Helpers.generate_random_string(10)
        response = ApiUser.create_user(email, password, name)
        assert response.status_code == 200
        assert response.json()['user'] == {'email': email, 'name': name}

    @allure.title('Создать пользователя, который уже зарегистрирован')
    def test_create_existing_user(self):
        email = Credential.email
        password = Credential.password
        name = Credential.name
        response = ApiUser.create_user(email, password, name)
        assert response.status_code == 403
        assert response.json()['success'] is False
        assert response.json()['message'] == 'User already exists'

    @allure.title('Создать пользователя и не заполнить одно из обязательных полей')
    def test_create_user_one_fields_empty(self):
        email = ''
        password = Credential.password
        name = Credential.name
        response = ApiUser.create_user(email, password, name)
        assert response.status_code == 403
        assert response.json()['success'] is False
        assert response.json()['message'] == 'Email, password and name are required fields'
