from flask_wel.webcomponent_base import FlaskWelApp, db
from flask import render_template, jsonify, request
from threading import Thread, Event
from requests import get, post
from time import sleep, monotonic
from random import randint, choice
from sample_data import sample_todos
import os

class Todo(db.Model):
    """Todo webcomponent model"""
    todo = db.Column(db.String(80))
    accountant = db.Column(db.String(80), default="Name")
    progress = db.Column(db.String(4), default="0%")


def data():
    return jsonify([ [str(task.index), task.todo, task.accountant, task.progress] for task in db.session.query(Todo.index, Todo.todo, Todo.accountant, Todo.progress).all() ])

class TodoApp(FlaskWelApp):
    def __init__(self):
        super(TodoApp, self).__init__(__name__)
        # Register <todo-item> webcomponent to use /todo/ endpoint blueprint and custom render from todo.html jinja template
        self.register_blueprint(Todo.configure_blueprint())
        # TodoApp main page
        self.add_url_rule('/', "TodoApp", lambda : render_template('app.html'))
        self.add_url_rule('/data', view_func=data)
        # Seed sample rows once, so the table demos at scale (see sample_data.py).
        with self.app_context():
            if not db.session.query(Todo).first():
                db.session.add_all(Todo(**row) for row in sample_todos())
                db.session.commit()

app = TodoApp()

thread_stop_event = Event()
def mock():
    """Simulate a client generating random data"""
    base = "http://127.0.0.1:" + os.environ.get("PORT", "5000")
    sleep(2)
    # One update every 50 ms (20/s, under the table's ~30/s display
    # ceiling): with 250 rows and 50/page, changes are visible often.
    deadline = monotonic()
    tasks = []
    while not thread_stop_event.isSet():
        try:
            if not tasks:
                tasks = get(base + "/todo/all").json()['items']
            task = get(base + "/todo/"+str(choice(tasks))).json()
            # Add some % to the task and POST it, wrapping past 100
            task['progress'] = str((int(task['progress'][0:-1])+randint(1, 5)) % 101)+'%'
            post(base + "/todo", json=task)
        except Exception:
            sleep(2)  # server not up yet (cold start)
            deadline = monotonic()
            continue
        deadline += 0.05
        sleep(max(0, deadline - monotonic()))

# Start at import so the demo also lives under gunicorn (Render),
# not only `python app.py`. One worker, so one mock thread.
Thread(target=mock, daemon=True).start()

if __name__ == "__main__":
    app.runApp()
    print("stopping...")
    thread_stop_event.set()
