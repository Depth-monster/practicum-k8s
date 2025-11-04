from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import socket
import os

app = Flask(__name__, template_folder="templates")

# Ожидаем полноценный URI вида:
# postgresql+psycopg2://USER:PASSWORD@HOST:PORT/DBNAME?sslmode=require&target_session_attrs=read-write
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ['DATABASE_URI']
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.String(200))
    complete = db.Column(db.Boolean, default=False)

UNAVAILABLE = ("unavailable", 503)
LIGHT_MODE = "light"
DARK_MODE = "dark"

alive = True
healthy = True
mode = os.environ.get('COLOR_SCHEME', LIGHT_MODE)

@app.route('/')
def index():
    if not healthy:
        return UNAVAILABLE
    incomplete = Todo.query.filter_by(complete=False).all()
    complete = Todo.query.filter_by(complete=True).all()
    return render_template('index.html',
                           incomplete=incomplete, complete=complete,
                           hostname=socket.gethostname(), mode=mode)

@app.route('/list')
def list_incomplete():
    if not healthy:
        return UNAVAILABLE
    return str([t.text for t in Todo.query.filter_by(complete=False).all()])

@app.route('/completed')
def list_completed():
    if not healthy:
        return UNAVAILABLE
    return str([t.text for t in Todo.query.filter_by(complete=True).all()])

@app.route('/add', methods=['POST'])
def add():
    if not healthy:
        return UNAVAILABLE
    todo = Todo(text=request.form['todoitem'], complete=False)
    db.session.add(todo)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/complete/<id>')
def complete(id):
    if not healthy:
        return UNAVAILABLE
    todo = Todo.query.filter_by(id=int(id)).first()
    if todo:
        todo.complete = True
        db.session.commit()
    return redirect(url_for('index'))

@app.route('/alive')
def hc_alive():
    return ("alive", 200) if alive else UNAVAILABLE

@app.route('/switch_alive', methods=['POST'])
def switch_alive():
    global alive
    alive = not alive
    return f"now alive = {alive}"

@app.route('/healthy')
def hc_healthy():
    return ("healthy", 200) if healthy else UNAVAILABLE

@app.route('/switch_healthy', methods=['POST'])
def switch_healthy():
    global healthy
    healthy = not healthy
    return f"now healthy = {healthy}"

if __name__ == '__main__':
    # Контекст приложения обязателен для create_all
    with app.app_context():
        db.create_all()
    # В контейнере слушать не 80, а 8000, а снаружи маппить порт как угодно
    app.run(debug=True, host='0.0.0.0', port=8000)
