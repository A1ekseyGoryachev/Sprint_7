# Sprint_7

## Финальный проект 7 спринта
<hr>

## Студент: Алексей Горячев

## <h>Когорта: #26+27</h>
<hr>

## <h>Project: Тестирование API Яндекс.Самокат</h>

## <h>Инструкция по запуску:</h>

### <h>1. Установите зависимости:</h>

> pip install -r requirements.txt</h>

### <h>2. Запустить все тесты и записать отчет:</h>

> pytest --alluredir=./allure-results

### <h>3. Посмотреть отчет по прогону html</h>

> allure serve ./allure-results


<hr>

<h3 align="left" style="color:yellow">Project files and description:</h3>

| Название файла             | Содержание файла                            |
|----------------------------|---------------------------------------------|
| allure-results.dir         | Папка с отчетами Allure                     |                                                               |
| tests.dir                  | Директория с тестами                        |
| test_courier.py            | Тесты на создание курьера                   |
| test_login.py              | Тесты на логин курьера                      |
| test_orders.py             | Тесты на создание заказа и список заказов   |
| courier_methods.py         | Методы для тестов на создание курьера       |
| login_methods.py           | Методы для тестов при авторизации           |
| order_methods.py           | Методы для тестов заказов                   |
| conftest.py                | Фикстуры                                    |
| data.py                    | Файл с url-ами                              |
| generators.py              | Файл для генерации тестовых данных          |
| README.md                  | README-файл                                 |
| requirements.txt           | Файл с зависимостями                        |
