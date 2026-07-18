# Student Management System (SMS)

A simple **Student Management System** built using **Django**.  
This project allows users to manage student records with features like adding, updating, deleting, searching, and sorting students.

## Features

- View total number of students on the home page
- Display all students
- Add new students
- Update existing student details
- Delete student records
- Search students by name
- Filter students by course
- Sort students by:
  - Name
  - Roll number
  - Created date
- Success messages after add, update, and delete operations

## Technologies Used

- Python
- Django
- HTML
- CSS
- Bootstrap 5
- SQLite Database (Default Django Database)

## Project Structure

```
student_management_system/
│
├── student_management_system/
│   ├── settings.py
│   ├── urls.py
│
├── students/
│   ├── migrations/
│   ├── templates/
│   │   ├── students/
│   │       ├── students_home.html
│   │       ├── students_list.html
│   │       ├── students_add.html
│   │       ├── students_update.html
│   │
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│
├── static/
│   └── css/
│       └── style.css
│
├── manage.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Navigate into the project folder

```bash
cd student_management_system
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/Mac**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install django
```

### 5. Apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a superuser (Optional)

To access the Django admin panel:

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

The application will be available at:

```
http://127.0.0.1:8000/
```

## URL Routes

| URL                      | Description            |
| ------------------------ | ---------------------- |
| `/`                      | Home page              |
| `/students-list/`        | View all students      |
| `/students-add/`         | Add a new student      |
| `/students-update/<id>/` | Update student details |
| `/students_delete/<id>/` | Delete a student       |

## Student Management Operations

### Add Student

Users can add a new student by entering student details through the student form.

### View Students

Displays all registered students with available search, filter, and sorting options.

### Update Student

Existing student information can be modified.

### Delete Student

Students can be removed after confirmation.

## Django Configuration

The application is registered in `settings.py`:

```python
INSTALLED_APPS = [
    'students',
]
```

The main URL configuration includes the students application:

```python
urlpatterns = [
    path('', include('students.urls'))
]
```

## Future Improvements

- Add user authentication and login system
- Add pagination for large student lists
- Add student profile images
- Add export functionality (CSV/PDF)
- Improve UI design
- Add API support using Django REST Framework

## License

This project is created for learning and educational purposes.
