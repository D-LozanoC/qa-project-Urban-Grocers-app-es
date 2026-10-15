import requests
import configuration as config
import data

def create_user(user_body):
    return requests.post(config.URL_SERVICE + config.CREATE_USER_PATH,
                  headers=data.headers,
                  json=user_body)

def get_auth_token(response):
    return response.json()['authToken']

def get_header_with_auth_token(auth_token):
    data.headers["Authorization"] = f"Bearer {auth_token}"
    return data.headers

def create_kit(kit_body, headers):
    return requests.post(config.URL_SERVICE + config.KITS_PATH,
                         headers=headers,
                         json=kit_body)

def get_kits(headers={}, id=None):
    return requests.get(config.URL_SERVICE + config.KITS_PATH + f"/?cardId={id}" if id is not None else "", headers=headers)

def update_kit(kit_body, id):
    return requests.put(config.URL_SERVICE + config.KITS_PATH + f"{id}",
                         json=kit_body)

def delete_kit(id):
    return requests.delete(config.URL_SERVICE + config.KITS_PATH + f"/{id}")
