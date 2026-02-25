from os import getenv

def getDbUri():
    user = getenv('DB_USER')
    password = getenv('DB_PASSWORD')
    db = getenv('DB_NAME')

    return f'postgresql://{user}:{password}@db/{db}'

class Config:
    SQLALCHEMY_DATABASE_URI = getDbUri()
    SQLALCHEMY_TRACK_MODIFICATIONS = False