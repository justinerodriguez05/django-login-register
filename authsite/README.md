# Django Login & Register

Simple login and sign-up pages built from the Figma design, using Django's built-in auth.

## Run it

```bash
python -m venv venv
venv\Scripts\activate        # Windows  (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ — you'll be sent to the login page.

## Pages
- `/login/`    Login
- `/register/` Create Account
- `/`          Home (login required)

## Files
- `accounts/forms.py`  login + register forms
- `accounts/views.py`  register + home views
- `templates/`         login.html, register.html, home.html
- `static/css/style.css` the design
