"""
Simple Todo Application with Login
A beginner-friendly Flask app that demonstrates:
- Session-based authentication
- JSON file storage
- User-specific todo lists
"""

from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import json
import os

# Initialize Flask app
app = Flask(__name__)
# Secret key for sessions (in production, use environment variable)
app.secret_key = 'your-secret-key-change-this-in-production'

# JSON file to store todos
TODOS_FILE = 'todos.json'


def load_todos():
    """
    Load todos from JSON file.
    Returns a dictionary where keys are usernames and values are lists of todos.
    """
    if os.path.exists(TODOS_FILE):
        try:
            with open(TODOS_FILE, 'r') as f:
                return json.load(f)
        except:
            return {}
    return {}


def save_todos(todos_dict):
    """
    Save todos to JSON file.
    Takes a dictionary of todos and writes it to the JSON file.
    """
    with open(TODOS_FILE, 'w') as f:
        json.dump(todos_dict, f, indent=2)


@app.route('/')
def index():
    """
    Home page - redirects to login if not logged in, otherwise to todos.
    """
    if 'username' in session:
        return redirect(url_for('todos'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    """
    Login page - handles both GET (show form) and POST (process login).
    """
    # If already logged in, redirect to todos page
    if 'username' in session:
        return redirect(url_for('todos'))
    
    # Handle form submission
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        
        # Simple validation - just check that username is not empty
        if username:
            # Store username in session
            session['username'] = username
            
            # Initialize todos for this user if they don't exist
            todos_dict = load_todos()
            if username not in todos_dict:
                todos_dict[username] = []
                save_todos(todos_dict)
            
            return redirect(url_for('todos'))
        else:
            # Username is empty, show error
            return render_template('login.html', error='Please enter a username')
    
    # GET request - show login form
    return render_template('login.html')


@app.route('/logout')
def logout():
    """
    Logout - clears the session and redirects to login.
    """
    session.clear()
    return redirect(url_for('login'))


@app.route('/todos', methods=['GET', 'POST'])
def todos():
    """
    Todos page - shows user's todos and handles adding new todos.
    Only accessible if logged in.
    """
    # Check if user is logged in
    if 'username' not in session:
        return redirect(url_for('login'))
    
    username = session['username']
    todos_dict = load_todos()
    user_todos = todos_dict.get(username, [])
    
    # Handle adding a new todo
    if request.method == 'POST':
        todo_text = request.form.get('todo', '').strip()
        
        if todo_text:
            # Add new todo to user's list
            new_todo = {
                'id': len(user_todos) + 1,
                'text': todo_text,
                'completed': False
            }
            user_todos.append(new_todo)
            
            # Save updated todos
            todos_dict[username] = user_todos
            save_todos(todos_dict)
        
        return redirect(url_for('todos'))
    
    # GET request - show todos page
    return render_template('todo.html', todos=user_todos, username=username)


@app.route('/delete/<int:todo_id>')
def delete_todo(todo_id):
    """
    Delete a todo by its ID.
    Only accessible if logged in.
    """
    # Check if user is logged in
    if 'username' not in session:
        return redirect(url_for('login'))
    
    username = session['username']
    todos_dict = load_todos()
    user_todos = todos_dict.get(username, [])
    
    # Remove todo with matching ID
    user_todos = [todo for todo in user_todos if todo['id'] != todo_id]
    
    # Reassign IDs to be sequential
    for i, todo in enumerate(user_todos, 1):
        todo['id'] = i
    
    # Save updated todos
    todos_dict[username] = user_todos
    save_todos(todos_dict)
    
    return redirect(url_for('todos'))


@app.route('/toggle/<int:todo_id>')
def toggle_todo(todo_id):
    """
    Toggle the completed status of a todo.
    Only accessible if logged in.
    """
    # Check if user is logged in
    if 'username' not in session:
        return redirect(url_for('login'))
    
    username = session['username']
    todos_dict = load_todos()
    user_todos = todos_dict.get(username, [])
    
    # Toggle the completed status
    for todo in user_todos:
        if todo['id'] == todo_id:
            todo['completed'] = not todo['completed']
            break
    
    # Save updated todos
    todos_dict[username] = user_todos
    save_todos(todos_dict)
    
    return redirect(url_for('todos'))


if __name__ == '__main__':
    # Run the Flask app
    # debug=True enables auto-reload on code changes (only for development!)
    app.run(debug=True, host='0.0.0.0', port=5000)
