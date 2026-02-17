# Rest API Assignments

Assignments showing different ways to send data using Django REST Framework.

## Requirements
- Python 3.10+
- pip

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Set `DJANGO_SECRET_KEY` in your environment before running the server.

If you are running an individual assignment without a shared requirements file,
install Django and djangorestframework in that assignment folder.

## Run
Each assignment is a standalone Django project. Start any assignment like this:
```bash
cd assignment1
python manage.py migrate
python manage.py runserver
```
Repeat the same for `assignment2`, `assignment3`, or `assignment4`.

## API / URLs
See each assignment's URL configuration for endpoints:
- assignment1/app/urls.py
- assignment2/app/urls.py
- assignment3/app/urls.py
- assignment4/app/urls.py

## Folder Layout
```
Rest_API/
  assignment1/
  assignment2/
  assignment3/
  assignment4/
```
