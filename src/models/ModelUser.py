from .entities.user import User

class ModelUser():
    @classmethod
    def login(cls, db, user):
        cursor = None
        try:
            cursor = db.cursor(dictionary=True)
            sql = """ SELECT id, nombre, password, fullname FROM usuarios
                      WHERE nombre = %s """
            cursor.execute(sql, (user.username,))
            row = cursor.fetchone()
            if row and User.check_password(row['password'], user.password):
                logged_user = User(
                    row['id'],  
                    row['nombre'],
                    row['password'],
                    row['fullname']
                )
                return logged_user
            
            return None
        except Exception as ex:
            raise Exception(ex)
        finally:
            if cursor is not None:
                cursor.close()

    @classmethod
    def get_by_id(cls, db, id):
        cursor = None
        try:
            cursor = db.cursor(dictionary=True)
            sql = """ SELECT id, nombre, fullname FROM usuarios
                      WHERE id = %s """
            cursor.execute(sql, (id,))
            row = cursor.fetchone()
            if row is not None:
                logged_user = User(
                    row['id'],
                    row['nombre'],
                    None,
                    row['fullname']
                )
                return logged_user
            return None
        except Exception as ex:
            raise Exception(ex)
        finally:
            if cursor is not None:
                cursor.close()
    @classmethod
    def register(cls, db, user):
        cursor = None
        try:
            cursor = db.cursor(dictionary=True)
            sql = """ INSERT INTO usuarios (nombre, password, fullname)
                      VALUES (%s, %s, %s) """
            hashed_password = User.generate_password(user.password)
            cursor.execute(sql, (user.username, hashed_password, user.fullname))
            db.commit()
            return True
        except Exception as ex:
            raise Exception(ex)
        finally:
            if cursor is not None:
                cursor.close()