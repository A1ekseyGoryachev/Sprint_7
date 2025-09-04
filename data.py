class Url:

    BASE_URL = 'https://qa-scooter.praktikum-services.ru'
    COURIER_URL = '/api/v1/courier'
    LOGIN_COURIER_URL = '/api/v1/courier/login'
    ORDER_URL = '/api/v1/orders'
    TRACK_NUMBER_URL = 'api/v1/orders/track?t='
    ORDER_ACCEPT_URL = 'api/v1/orders/accept/'
    COURIER_ID_PARAMS_URL = '?courierId='

class Keys:
    OK = 'ok'
    CODE = 'code'
    MESSAGE = 'message'
    ID = 'id'
    LOGIN = 'login'
    PASSWORD = 'password'
    TRACK = 'track'
    ORDERS = 'orders'

class StatusCodes:
    OK = 200
    CREATED = 201
    BAD_REQUEST = 400
    NOT_FOUND = 404
    CONFLICT = 409

class Messages:
    LOGIN_EXISTS = 'Этот логин уже используется. Попробуйте другой.'
    NOT_ALL_DATA = 'Недостаточно данных для создания учетной записи'
    ACCOUNT_NOT_FOUND = 'Учетная запись не найдена'
    NOT_ENOUGH_LOGIN_DATA = 'Недостаточно данных для входа'
