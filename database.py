from os import getenv

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

load_dotenv()

db_url = getenv("DATABASE_URL")
if not db_url:
    raise RuntimeError("DATABASE_URL is missing. Set it in the project root .env file.")

engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
