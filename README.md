# 📱 Electronics Network

## 🔗 URL адреса
Веб-интерфейсы

http://localhost:8000/admin/

http://localhost:8000/swagger/

http://localhost:8000/redoc/

http://localhost:8000/api-auth/

API Endpoints

GET    http://localhost:8000/api/network-nodes/

POST   http://localhost:8000/api/network-nodes/

GET    http://localhost:8000/api/network-nodes/{id}/

PUT    http://localhost:8000/api/network-nodes/{id}/

PATCH  http://localhost:8000/api/network-nodes/{id}/

DELETE http://localhost:8000/api/network-nodes/{id}/

## 📦 requirements.txt

Django==3.2.16

djangorestframework==3.13.1

psycopg2-binary==2.9.5

django-filter==21.1

drf-yasg==1.21.4

## Database
DB_NAME=electronics_db

DB_USER=postgres

DB_PASSWORD=yourpassword

DB_HOST=localhost

## 📝 Примеры API запросов
1. Создание элемента сети

curl -X POST http://localhost:8000/api/network-nodes/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Basic $(echo -n 'admin:password123' | base64)" \
  -d '{
    "name": "Электроникс Завод",
    "node_type": "factory",
    "email": "factory@example.com",
    "country": "Россия",
    "city": "Москва",
    "street": "Ленина",
    "house_number": "10",
    "products": [1]
  }'
2. Получение с фильтрацией
bash
curl -X GET "http://localhost:8000/api/network-nodes/?country=Россия" \
  -H "Authorization: Basic $(echo -n 'admin:password123' | base64)"
3. Получение одного элемента
bash
curl -X GET "http://localhost:8000/api/network-nodes/1/" \
  -H "Authorization: Basic $(echo -n 'admin:password123' | base64)"
4. Частичное обновление
bash
curl -X PATCH http://localhost:8000/api/network-nodes/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Basic $(echo -n 'admin:password123' | base64)" \
  -d '{
    "city": "Санкт-Петербург"
  }'
## 🔧 Полезные команды

### Проверка кода
```
python manage.py check
```
### Создание миграций
```
python manage.py makemigrations
```
### Показать URL
```
python manage.py show_urls
```

## 📊 Пример JSON ответа API
{
  "id": 1,

  "name": "Завод Электроники",

  "node_type": "factory",

  "email": "factory@example.com",

  "country": "Россия",

  "city": "Москва",

  "street": "Ленина",

  "house_number": "10",

  "products": [1, 2],

  "supplier": null,

  "supplier_name": null, 

  "debt": "0.00",

  "created_at": "2024-01-15T10:30:00Z",

  "hierarchy_level": 0
}

## 🛠 Устранение проблем

### Ошибка: No module named 'psycopg2'
```
pip install psycopg2-binary
```
### Ошибка: Database does not exist
```
createdb electronics_db
```
### Ошибка: Migration conflicts
```
rm -rf network/migrations/
python manage.py makemigrations network
python manage.py migrate
```

## 🎯 Быстрая проверка

### Проверьте что все работает:
curl http://localhost:8000/swagger/ # Должен открыться Swagger

curl http://localhost:8000/api/network-nodes/ # Должна быть 403 без авторизации


