import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Load database configuration from environment variables
db_user = os.getenv('DB_USER')
db_password = os.getenv('DB_PASSWORD')
db_host = os.getenv('DB_HOST')
db_port = os.getenv('DB_PORT')
db_name = os.getenv('DB_NAME')

# Construct the JDBC URL
jdbc_url = f"jdbc:mysql://{db_host}:{db_port}/{db_name}"

# Database connection properties
connection_properties = {
    "user": db_user,
    "password": db_password,
    "driver": os.getenv('DB_DRIVER')
}