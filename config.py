# class Config:
#     SQLALCHEMY_DATABASE_URI = "postgresql://postgres:Sql@2024@localhost/temp_db_vv"
#     SQLALCHEMY_TRACK_MODIFICATIONS = False
#     SECRET_KEY = "Wfz9i5MPukvNRYbXlDDaXw=="

class Config:
    SQLALCHEMY_DATABASE_URI = "postgresql://postgres:Sql%402024@localhost/temp_db_vv"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "Wfz9i5MPukvNRYbXlDDaXw=="
