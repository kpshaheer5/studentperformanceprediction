# Student Project with Admin

This is a Flask web application with admin login functionality.

## Prerequisites

- Python 3.x
- pip

## Installation

1. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Setup

1. Initialize the database:
   ```
   python init_db.py
   ```
   This creates the SQLite database and adds a default admin user (username: admin, password: admin123).

## Running the Application

1. Start the Flask development server:
   ```
   python app.py
   ```

2. Open your web browser and go to `http://127.0.0.1:5000/`

## Usage

- Visit the home page at `/`
- Admin login at `/admin_login` (use username: admin, password: admin123)
- Dashboard at `/dashboard` (requires admin login)

## Notes

- The application loads a machine learning model (`model.pkl`), but this file is not present in the repository. If the model is required for additional functionality, ensure `model.pkl` is available in the root directory.
- The app runs in debug mode by default.

## Troubleshooting

- If you encounter import errors, ensure all dependencies are installed.
- If the database is corrupted, delete `database.db` and re-run `init_db.py`.
- For any other issues, check the console output when running the app.