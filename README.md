# Restaurant API Project

## Project Overview
The Restaurant API is a Django REST Framework-based application that allows users to view restaurants and their menu items, like restaurants and menu items, and save their favorite menu items.

Restaurants and Menu Items are managed only by the Super Admin through the Django Admin Panel.

## Technologies Used
- Python
- Django 5.2
- Django REST Framework
- MySQL / SQLite (mention the database actually used)
- JWT Authentication (Simple JWT)
- Postman
- Pillow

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
- Add, Update and Delete Restaurants through Django Admin Panel (Super Admin only)

### 3. Menu Item Management
- View All Menu Items
- View Menu Item by ID
- Add, Update and Delete Menu Items through Django Admin Panel (Super Admin only)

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

## Authentication and Permissions
- JWT-based authentication is implemented.
- Public users can view Restaurants and Menu Items.
- Only Super Admin can manage Restaurants and Menu Items through Django Admin.
- Authenticated users can like Restaurants and Menu Items.
- Authenticated users can save Menu Items.
- Users can access and manage only their own Like and Save records.
- Duplicate Like/Save records are restricted using unique constraints (where implemented).

## API Testing
All APIs have been tested using Postman, including:
- GET, POST, PUT, PATCH and DELETE requests where applicable.
- JWT authentication.
- Permission verification.
- User-wise data access.
- Invalid IDs and duplicate request validation.

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone <your-github-repository-url>
   ```

2. Navigate to the project directory:

   ```bash
   cd Restaurant-API
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the virtual environment:

   ```bash
   source venv/bin/activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Configure database and environment variables in `.env`.

7. Apply migrations:

   ```bash
   python manage.py migrate
   ```

8. Create a Super Admin:

   ```bash
   python manage.py createsuperuser
   ```

9. Run the development server:

   ```bash
   python manage.py runserver
   ```

10. Open Django Admin:

    ```text
    http://127.0.0.1:8000/admin/
    ```

## API Documentation
Use Postman to test the available API endpoints. JWT access tokens are required for protected endpoints.

## Author
Your Name
