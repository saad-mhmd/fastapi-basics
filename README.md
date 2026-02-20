# FastAPI ToDo App

This is a full-stack ToDo application built using FastAPI, created while following the [FastAPI - The Complete Course](https://www.udemy.com/course/fastapi-the-complete-course) on Udemy.

## Features

- **FastAPI** for the backend REST API.
- **SQLAlchemy** for ORM and database interactions (PostgreSQL).
- **Jinja2** for server-side template rendering.
- **Bootstrap** for frontend styling.
- **Authentication** using JWT (JSON Web Tokens).

## Project Structure

The project is structured to separate concerns:
- `routers/`: Contains API endpoints organized by functionality (auth, todos, admin, users).
- `templates/`: HTML files for the frontend.
- `models.py`: Database models.
- `database.py`: Database connection configuration.

## How to Run

1. Clone the repository.
2. Install dependencies (ensure you have a virtual environment).
3. Ensure PostgreSQL is running and the connection string in `database.py` is correct.
4. Run the server:
   ```bash
   uvicorn main:app --reload
   ```