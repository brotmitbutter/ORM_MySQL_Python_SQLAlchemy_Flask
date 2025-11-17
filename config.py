import os
class Config:
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://developer:DevPass1E!@localhost/Northwind'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = True