from werkzeug.security import check_password_hash, generate_password_hash
from flask_login import UserMixin

class User(UserMixin):

    def __init__(self, id, username, password, fullname="") -> None:
        self.id = id
        self.username = username
        self.password = password
        self.fullname = fullname

    @staticmethod
    def check_password( hashed_password, password):
        """Verifica si la contraseña ingresada coincide con el hash almacenado"""
        return check_password_hash(hashed_password, password)
    @staticmethod
    def generate_password( password):
        """Genera un hash para la contraseña"""
        return generate_password_hash(password)