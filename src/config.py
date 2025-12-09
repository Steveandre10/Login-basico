class Config:
    SECRECT_KEY = "hola123" 


class DevelopmentConfig(Config):
    DEBUG=True
    MYSQL_HOST = 'localhost'
    MYSQL_USER = 'root'
    MYSQL_PASSWORD = ''
    MYSQL_DB = 'pagina_web'

config={
    'development': DevelopmentConfig
}