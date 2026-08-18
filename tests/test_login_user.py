import allure
from api_methods import ApiUser
from helpers import Helpers
from data import Credential, Message


class TestLoginUser:
    @allure.title('Логин под существующим пользователем')
    def test_login_user(self):
        # Создаём пользователя
        email = Helpers.generate_random_email(10)
        password = Helpers.generate_random_string(10)
        name = Helpers.generate_random_string(10)
        ApiUser.create_user(email, password, name)

        # Логинимся под созданным пользователем
        response = ApiUser.login_user(email, password, name)
        assert response.status_code == 200
        assert response.json()['user'] == {'email': email, 'name': name}

        # Удаляем созданного пользователя
        response = ApiUser.login_user(email, password, name)
        access_token = response.json()['accessToken']
        response = ApiUser.delete_user(access_token)
        assert response.status_code == 202
        assert response.json()['message'] == Message.user_removed

    @allure.title('Логин с неверным логином')
    def test_login_user_incorrect_login(self):
        email = Helpers.generate_random_email(10)
        password = Credential.password
        name = Credential.name
        response = ApiUser.login_user(email, password, name)
        assert response.status_code == 401
        assert response.json()['message'] == Message.incorrect

    @allure.title('Логин с неверным паролем')
    def test_login_user_incorrect_password(self):
        email = Credential.email
        password = Helpers.generate_random_string(10)
        name = Credential.name
        response = ApiUser.login_user(email, password, name)
        assert response.status_code == 401
        assert response.json()['message'] == Message.incorrect
