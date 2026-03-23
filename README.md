# Setup Guide for Todo App
## Introduction
This is a REST API for managing todo items. The API uses JWT authentication and Supabase for database operations.

## Prerequisites
* Python 3.9+
* pip
* Supabase account
* Railway account (optional)

## Installation
1. Clone the repository: `git clone https://github.com/your-username/todo-app.git`
2. Create a new virtual environment: `python -m venv venv`
3. Activate the virtual environment:
	* On Linux/Mac: `source venv/bin/activate`
	* On Windows: `venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`

## Environment Variables
Create a new file named `.env` in the root directory and add the following environment variables:
* `SUPABASE_URL`: Your Supabase URL
* `SUPABASE_KEY`: Your Supabase key
* `JWT_SECRET`: A secret key for JWT authentication

Example:
```makefile
SUPABASE_URL=https://your-supabase-url.supabase.co
SUPABASE_KEY=your-supabase-key
JWT_SECRET=your-jwt-secret
```

## Running the Application
1. Run the application: `uvicorn main:app --host 0.0.0.0 --port 8000`
2. Open a web browser and navigate to `http://localhost:8000/docs` to access the API documentation

## Deploying to Railway
1. Create a new Railway project
2. Link your GitHub repository to Railway
3. Configure the environment variables in Railway
4. Deploy the application to Railway

## API Endpoints
The API has the following endpoints:
* `POST /users`: Create a new user
* `GET /users`: Get all users
* `GET /users/{user_id}`: Get a user by ID
* `POST /todos`: Create a new todo item
* `GET /todos`: Get all todo items
* `GET /todos/{todo_id}`: Get a todo item by ID

## API Documentation
The API documentation is available at `http://localhost:8000/docs` or `https://your-railway-app-url.com/docs` after deployment.