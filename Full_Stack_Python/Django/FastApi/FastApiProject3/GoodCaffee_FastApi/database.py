import pymysql
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os

load_dotenv()  # Load environment variables from .env file

MYSQL_USER = os.getenv("MYSQL_USER", "")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "")
MYSQL_HOST = os.getenv("MYSQL_HOST", "")
MYSQL_DB = os.getenv("MYSQL_DB", "")
# Validate required environment variables
missing = [name for name, val in (
    ("MYSQL_USER", MYSQL_USER),
    ("MYSQL_PASSWORD", MYSQL_PASSWORD),
    ("MYSQL_HOST", MYSQL_HOST),
    ("MYSQL_DB", MYSQL_DB),
) if not val]
if missing:
    raise RuntimeError(f"Missing required environment variables: {', '.join(missing)}")

# Ensure the database exists. Connect without specifying a database first.
connection = pymysql.connect(host=MYSQL_HOST, user=MYSQL_USER, password=MYSQL_PASSWORD)
cursor = connection.cursor()
cursor.execute(f"CREATE DATABASE IF NOT EXISTS {MYSQL_DB}")
connection.commit()
cursor.close()
connection.close()
# DATABASE_URL = "mysql+pymysql://root:root@localhost/goodcaffee_db"
DATABASE_URL =(f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}"
               f"@{MYSQL_HOST}/{MYSQL_DB}")



engine = create_engine(
    DATABASE_URL,
    echo=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()