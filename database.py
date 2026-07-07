# database connection

from langchain_community.utilities import SQLDatabase

db = SQLDatabase.from_uri("sqlite:///sample.db")
