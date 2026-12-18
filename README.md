# SAFFRON & OAK – Restaurant Management System

Needs Python 3.10+.

    python -m venv venv
    venv\Scripts\activate          (Linux/Mac: source venv/bin/activate)
    pip install -r requirements.txt
    python manage.py makemigrations shop
    python manage.py migrate
    python manage.py seed
    python manage.py createsuperuser
    python manage.py test shop
    python manage.py runserver

Site: http://127.0.0.1:8000/
Staff: log in at /admin/, then open /dashboard/.
Add dish photos in /admin/ under Dishes.

This setup is for local use. Before deploying, set DEBUG=0, SECRET_KEY and
ALLOWED_HOSTS, and configure static/media file serving.
