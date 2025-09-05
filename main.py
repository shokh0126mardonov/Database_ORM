from sqlalchemy import (
    create_engine, 
    URL,
    MetaData
    )
from sqlalchemy.orm import(
    sessionmaker
)
from config import HOST,PASSWORD,PORT,USER,NAME

url_object = URL.create(
    "postgresql+psycopg2",
    username=NAME,
    password=PASSWORD,  
    host=HOST,
    port=PORT,
    database=USER,
)

engine = create_engine(url_object)

Base = MetaData()

Session = sessionmaker(engine)

