import asyncpg
import os
import ssl
from peewee import PostgresqlDatabase
from urllib.parse import urlparse
from dotenv import load_dotenv   # <-- AÑADIR ESTO

# Cargar variables del archivo .env
load_dotenv()                     # <-- AÑADIR ESTO

DATABASE_URL = os.environ["DATABASE_URL"]
url = urlparse(DATABASE_URL)

# --- ASYNCPG (CON SSL) ---
async def connect_db():
    ssl_context = ssl.create_default_context()
    return await asyncpg.connect(DATABASE_URL, ssl=ssl_context)

# --- PEEWEE (CON SSL) ---
db = PostgresqlDatabase(
    database=url.path[1:],
    user=url.username,
    password=url.password,
    host=url.hostname,
    port=url.port,
    sslmode="require"
)
