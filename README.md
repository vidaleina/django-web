# Django Website

A simple, modern Django website with a beautiful UI.

## Features

- 🎨 Modern and responsive design
- 🚀 Fast and secure
- 📱 Mobile-friendly interface
- 🎯 Clean code structure

## Setup

1. **Activate the virtual environment** (Windows):
   ```cmd
   venv\Scripts\activate.bat
   ```

2. **Install dependencies** (if not already installed):
   ```cmd
   pip install -r requirements.txt
   ```

3. **Run migrations**:
   ```cmd
   python manage.py migrate
   ```

4. **Create a superuser** (optional, for admin access):
   ```cmd
   python manage.py createsuperuser
   ```

5. **Run the development server**:
   ```cmd
   python manage.py runserver
   ```

6. **Open your browser** and visit:
   - Home page: http://127.0.0.1:8000/
   - About page: http://127.0.0.1:8000/about/
   - Admin panel: http://127.0.0.1:8000/admin/

## Project Structure

```
django-web/
├── home/              # Main app
│   ├── templates/     # HTML templates
│   ├── views.py       # View functions
│   └── urls.py        # URL routing
├── mysite/            # Project settings
│   ├── settings.py    # Django settings
│   └── urls.py        # Main URL configuration
├── manage.py          # Django management script
└── requirements.txt   # Python dependencies
```

## Technologies Used

- Django 4.2.26
- Python 3.13
- SQLite (default database)

## License

This project is open source and available for learning purposes.

"# django-web" 
