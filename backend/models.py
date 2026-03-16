from sqlalchemy import Table, Column, Integer, String
from db import metadata, engine

users = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("username", String(50), unique=True, nullable=False),
    Column("password_hash", String(255), nullable=False),
)

metadata.create_all(engine)
