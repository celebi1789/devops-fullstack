from models import users
from db import engine
import bcrypt

username = "ivan"
password = "1234"

password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

with engine.connect() as conn:
    conn.execute(users.insert().values(username=username, password_hash=password_hash))
    conn.commit()

print("User created!")
