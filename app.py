
from flask import Flask
from config import Config
from extensions import db, bcrypt, login_manager
from routes import register_routes
from markupsafe import Markup
from models import User
import os

app = Flask(__name__)

# ✅ Set SQLite DB path inside /app (Docker volume mount point)
db_path = os.path.join('/app', 'mydb.sqlite')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'

# ✅ Load other configurations
app.config.from_object(Config)

# Initialize extensions
db.init_app(app)
bcrypt.init_app(app)
login_manager.init_app(app)

# ✅ User loader for Flask-Login
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ✅ Jinja filter to convert new lines to <br>
@app.template_filter('nl2br')
def nl2br_filter(s):
    if not s:
        return ''
    return Markup(s.replace('\n', '<br>'))

# Register routes
register_routes(app)

# ✅ Create tables if not exist
with app.app_context():
    db.create_all()

# ✅ Run Flask app on 0.0.0.0 for Docker
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)


