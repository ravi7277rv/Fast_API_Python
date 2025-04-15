# Importing the Libraries and modules
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# It creates a base class that your SQLAlchemy models will inherit from.
Base = declarative_base()

# Configuring the dotenv
load_dotenv()

# Acquiring the database details from the .env file
db_username = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_name = os.getenv("DB_NAME")
db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT")

# Declaring the url of the database for the postgressql
database_url = f"postgresql://{db_username}:{db_password}@{db_host}:{db_port}/{db_name}"


"""
This line creates a connection engine to your database.
It’s the object that SQLAlchemy uses to:
    Communicate with your database
    Send and execute SQL queries
    Manage database connections under the hood
"""
engine = create_engine(database_url)

"""
It creates a factory for new database sessions — like a “template” you can call anytime you want to interact with the database.
1.) sessionmaker(...) :-
        ->This is a constructor for SQLAlchemy session objects. "Create a new DB session, connected to our engine, using these specific settings."
2). autocommit=False :- 
        ->Means SQLAlchemy won’t commit changes to the DB automatically. You’ll have to call db.commit() manually.
3). autoflush=False :-
        ->SQLAlchemy won't automatically push pending changes to the database before queries. You control when things get written. Typically set to False unless you know you need it.
4).bind=engine :-
        ->Tells the session which database connection (engine) to use.
"""
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
