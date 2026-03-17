from dotenv import load_dotenv
import os

load_dotenv()

class DBConfig:
    def __init__(self):
        #Загрузка конфигурации из .env
        self.postgres_host = os.getenv('DB_HOST')
        self.postgres_port = int(os.getenv('DB_PORT'))
        self.postgres_user = os.getenv('DB_USER')
        self.postgres_password = os.getenv('DB_PASSWORD')
        self.postgres_db_name = os.getenv('DB_NAME')

        if not self.postgres_host:
            raise ValueError("DB_HOST is not set in .env")
        if not self.postgres_port:
            raise ValueError("DB_PORT is not set in .env")
        if not self.postgres_user:
            raise ValueError("DB_USER is not set in .env")
        if not self.postgres_password:
            raise ValueError("DB_PASSWORD is not set in .env")
        if not self.postgres_db_name:   
            raise ValueError("DB_NAME is not set in .env")