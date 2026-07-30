# Recipe App

A simple Django web application for creating, viewing, updating, and deleting recipes. Built as a hands-on project while learning Django fundamentals — models, views, templates, and file uploads.

## Features

- Add a new recipe with a name, description, and image
- View all saved recipes
- Update an existing recipe's details or image
- Delete a recipe

## Tech Stack

- **Backend:** Django 6.0
- **Database:** SQLite (default, for local development)
- **Image handling:** Pillow

## Project Structure

```
Recipe_app/
├── Recipe_app/          # Project settings, URLs, WSGI/ASGI config
├── Vegeies/              # Main app: models, views, templates
│   ├── models.py         # Recipe model
│   ├── views.py           # Create/list, update, delete views
│   └── templates/         # HTML templates
├── media/                 # Uploaded recipe images (created at runtime)
├── manage.py
└── requirements.txt
```

## Setup & Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/iraleGurudatta/Recipe_app.git
   cd Recipe_app
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations**
   ```bash
   python manage.py migrate
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

6. Open `http://127.0.0.1:8000/` in your browser.

## Notes

- This is a learning project focused on practicing core Django CRUD patterns. It does not currently include user authentication, so all recipes are visible and editable by anyone using the app.
- `DEBUG` is set to `True` for local development only — do not deploy this configuration as-is.

## License

This project is for personal learning purposes.
