from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from flask_wtf.csrf import CSRFProtect
from src.config import config
from flask_login import LoginManager, login_user, logout_user, login_required

from models.ModelUser import ModelUser
from models.entities.user import User

app = Flask(__name__) 
app.secret_key = 'hola123'

# inicializar configuración y CSRF aquí (no solo en __main__)
app.config.from_object(config['development'])
csrf = CSRFProtect()
csrf.init_app(app)

# Configura LoginManager y vista de login por defecto
login_manager_app = LoginManager(app)
login_manager_app.login_view = 'login'

def get_db():
    """Crea y devuelve una nueva conexión a la base de datos."""
    return mysql.connector.connect(
        host=config['development'].MYSQL_HOST,
        user=config['development'].MYSQL_USER,
        password=config['development'].MYSQL_PASSWORD,
        database=config['development'].MYSQL_DB
    )

# Configura el manejador de inicio de sesión de Flask-Login
# Este componente controla la autenticación de usuarios, las sesiones activas
# y protege las rutas que requieren inicio de sesión.
login_manager_app = LoginManager(app)


# Función que Flask-Login utiliza para cargar el usuario activo en la sesión
# Recibe el 'id' del usuario almacenado en la sesión y lo busca en la base de datos.
@login_manager_app.user_loader
def load_user(id):
    db = get_db()
    user = ModelUser.get_by_id(db, id)
    db.close()
    return user

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods = ['GET', 'POST'])
def login():
    if request.method == 'POST':

        #crear el objeto user temporal
        user=User(0, request.form['nombre'], request.form['password'])

        #llamar el objeto para verificar si el usuario existe
        db = get_db()
        logged_user = ModelUser.login(db,user)
        db.close()

        if logged_user:

            login_user(logged_user)
            return redirect(url_for('home'))
        else:
            flash("Contraseña o Usuarios invalidos...")
            return render_template('auth/login.html')

    return render_template('auth/login.html')

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/register', methods = ['GET', 'POST'])
def register():
    if request.method == 'POST':
        #crear un objeto user temporal
        username = request.form['username']
        fullname = request.form['fullname']
        password = request.form['password']
        new_user = User(0, username, password, fullname)
        
        #llamar al modelo para registar al usuario
        db = get_db()
        registered_user = ModelUser.register(db, new_user)
        db.close()
        if registered_user != None:
            flash("Registro exitoso. Ahora puedes iniciar sesión.")
            return redirect(url_for('login'))
        else:
            flash("Error en el registro. Inténtalo de nuevo.")
            return render_template('auth/register.html')
    return render_template('auth/register.html')

#protege la ruta para que solo usuarios autenticados entren

@app.route('/home')
@login_required
def home():
    return render_template('home.html')


def status_401(error):
    return redirect(url_for('login'))

def status_404(error):
    return render_template('error/404.html'), 404    

if __name__ == '__main__':
    app.register_error_handler(401, status_401)
    app.register_error_handler(404, status_404)
    app.run()

