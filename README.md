# Restaurant API Project

## Project Overview

The Restaurant API is a Django REST Framework-based application that allows users to view restaurants and their menu items, like restaurants and menu items, and save their favorite menu items.

Restaurants and Menu Items are managed only by the Super Admin through the Django Admin Panel.

The project also includes advanced Django concepts such as caching, signals, sessions, cookies, Redis integration, and Celery for asynchronous background tasks.

## Technologies Used

- Python
- Django 5.2
- Django REST Framework
- SQLite Database
- JWT Authentication (Simple JWT)
- Redis
- Celery
- Django Cache
- Django Signals
- Django Sessions and Cookies
- SMTP Email Integration
- Pillow
- Postman
- Git and GitHub

## Features

### 1. User Management

- User Registration
- User Login using JWT Authentication
- User Logout using Refresh Token Blacklisting
- User Profile (GET, PUT, PATCH, DELETE)
- Forgot Password
- Reset Password using Email Verification

### 2. Restaurant Management

- View All Restaurants
- View Restaurant by ID
- Add Restaurants through Django Admin Panel
- Update Restaurants through Django Admin Panel
- Delete Restaurants through Django Admin Panel
- Super Admin-only management

### 3. Menu Item Management

- View All Menu Items
- View Menu Item by ID
- Add Menu Items through Django Admin Panel
- Update Menu Items through Django Admin Panel
- Delete Menu Items through Django Admin Panel
- Super Admin-only management

### 4. Restaurant Like

- Like a Restaurant
- View All Restaurant Likes
- View Restaurant Like by ID
- Unlike a Restaurant
- Prevent Duplicate Likes

### 5. Menu Item Like

- Like a Menu Item
- View All Menu Item Likes
- View Menu Item Like by ID
- Unlike a Menu Item
- Prevent Duplicate Likes

### 6. Menu Item Save

- Save Menu Items
- View All Saved Menu Items
- View Saved Menu Item by ID
- Remove Saved Menu Items

## Advanced Django Implementations

### 1. Django Cache

- Implemented Per-View Caching for GET APIs.
- Cached API responses to improve performance.
- Reduced repeated database queries for cached responses.

### 2. Django Signals

- Implemented `post_save` and `post_delete` signals.
- Automatically clears relevant cache when Restaurant or Menu Item records are created, updated, or deleted.

### 3. Django Sessions

- Implemented session management.
- Stored recently viewed Restaurant IDs in user sessions.
- Maintained the latest five recently viewed restaurants.
- Retrieved recently viewed restaurant details using session data.

### 4. Django Cookies

- Implemented cookie creation and management.
- Stored the user's preferred restaurant category.
- Implemented GET, POST, and DELETE operations for cookies.

### 5. Redis Integration

- Integrated Redis as the Django caching backend.
- Configured Redis using `django-redis`.
- Tested cache set, get, and delete operations.
- Used Redis for storing cached API responses.

### 6. Celery Integration

- Installed and configured Celery.
- Integrated Redis as the Celery message broker.
- Configured Redis as the Celery result backend.
- Created and executed background tasks using `@shared_task`.
- Configured and started the Celery Worker.
- Implemented asynchronous email sending using Django SMTP.
- Tested background task execution and email delivery successfully.

## Authentication and Permissions

- JWT-based authentication is implemented.
- Public users can view Restaurants and Menu Items.
- Only Super Admin can manage Restaurants and Menu Items through Django Admin.
- Authenticated users can like Restaurants and Menu Items.
- Authenticated users can save Menu Items.
- Users can access and manage only their own Like and Save records.
- Duplicate Like/Save records are restricted using unique constraints where implemented.

## API Testing

All APIs have been tested using Postman, including:

- GET, POST, PUT, PATCH and DELETE requests where applicable.
- JWT authentication.
- Permission verification.
- User-wise data access.
- Invalid IDs and duplicate request validation.
- Password reset email verification.
- Restaurant and Menu Item API testing.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd Restaurant-API
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Configure your database, email SMTP credentials, and other required settings in the `.env` file.

### 7. Apply Migrations

```bash
python manage.py migrate
```

### 8. Create a Super Admin

```bash
python manage.py createsuperuser
```

### 9. Start Redis Server

```bash
sudo systemctl start redis-server
```

Check Redis:

```bash
redis-cli ping
```

Expected output:

```text
PONG
```

### 10. Run the Django Development Server

```bash
python manage.py runserver
```

### 11. Start Celery Worker

Open a separate terminal, activate the virtual environment, navigate to the project directory, and execute:

```bash
celery -A project worker --loglevel=info
```

Keep the Celery Worker running to process background tasks such as asynchronous emails.

### 12. Open Django Admin

```text
http://127.0.0.1:8000/admin/
```

## API Documentation

Use Postman to test the available API endpoints.

JWT access tokens are required for protected endpoints. Public endpoints can be accessed without authentication.

