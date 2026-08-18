import curl
import requests


class ApiUser:
    @staticmethod
    def create_user(email: str, password: str, name: str):
        payload = {
            "email": email,
            "password": password,
            "name": name
        }
        return requests.post(url=curl.CREATE_USER_API, json=payload)

    @staticmethod
    def delete_user(token: str):
        # , email: str, password: str, name: str
        # payload = {
        #     "email": email,
        #     "password": password,
        #     "name": name
        # }
        # return requests.delete(url=curl.USER_API, json=payload)
        headers = {"Authorization": token}
        return requests.delete(url=curl.USER_API, headers=headers)

    @staticmethod
    def login_user(email: str, password: str, name: str):
        payload = {
            "email": email,
            "password": password,
            "name": name
        }
        return requests.post(url=curl.LOGIN_USER_API, json=payload)

    @staticmethod
    def change_user(token: str, email: str, password: str, name: str):
        headers = {"Authorization": token}
        payload = {
            "email": email,
            "password": password,
            "name": name
        }
        return requests.patch(url=curl.USER_API, headers=headers, json=payload)

    @staticmethod
    def get_user(token: str):
        headers = {"Authorization": token}
        return requests.get(url=curl.USER_API, headers=headers)


class ApiOrder:
    @staticmethod
    def create_order(ingredients):
        payload = {
            "ingredients": ingredients
        }
        return requests.post(url=curl.ORDER_API, json=payload)

    @staticmethod
    def get_orders(token: str):
        headers = {"Authorization": token}
        return requests.get(url=curl.ORDER_API, headers=headers)
