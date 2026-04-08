import pymysql

class Config:
    #Datos de conexion para MySQL (ajustar según tus credenciales
    USER = 'root'          #Usuario de MySQL
    PASSWORD = ''     #Contraseña de MySQL
    HOST = 'localhost'     #Host donde corre MySQL (localhost por defecto)
    DATABASE = 'db_productos' #Nombre de la base de datos
    
    #URL de conexión para SQLAlchemy usando el conector pymysql
    SQLALCHEMY_DATABASE_URI = f'mysql+pymysql://{USER}:{PASSWORD}@{HOST}/{DATABASE}'
    
    #Desactiva el rastreo de modificaciones para evitar advertencias
    SQLALCHEMY_TRACK_MODIFICATIONS = False