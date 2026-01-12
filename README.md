# Simple Todo App with Login

A beginner-friendly Flask application that demonstrates basic web development concepts:
- Session-based authentication
- JSON file storage
- User-specific data (each user sees only their own todos)

## Features

- Simple username-based login (no password required)
- Add, delete, and mark todos as complete
- Each user has their own separate todo list
- Data persists in a JSON file

## Installation

1. Install Python 3.7 or higher
2. Install Flask:
   ```bash
   pip install -r requirements.txt
   ```

## Running the App

Simply run:
```bash
python app.py
```

Then open your browser and go to: `http://localhost:5000`

## How to Use

1. **Login**: Enter any username on the login page (no password needed)
2. **Add Todos**: Type a todo in the input field and click "Add Todo"
3. **Complete Todos**: Click "Complete" to mark a todo as done
4. **Delete Todos**: Click "Delete" to remove a todo
5. **Logout**: Click "Logout" to end your session

## Project Structure

```
ai-todo-app/
├── app.py              # Main Flask application
├── templates/
│   ├── login.html      # Login page
│   └── todo.html       # Todo list page
├── todos.json          # Data storage (created automatically)
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## How It Works

- **Sessions**: Flask sessions store the logged-in username
- **Storage**: Todos are saved in `todos.json` file
- **User Isolation**: Each username has their own list of todos
- **No Database**: Everything uses simple JSON file storage

## Notes for Beginners

- The `app.secret_key` is used to sign session cookies (change it in production!)
- Sessions allow the app to remember who is logged in
- JSON file storage is simple but not suitable for production (use a real database)
- All routes check if the user is logged in before showing data
