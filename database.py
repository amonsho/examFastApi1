import asyncpg
from contextlib import asynccontextmanager

DB_CONFIG = {
    "host" : "localhost",
    "port" : 5432,
    "database" : "examfastapi",
    "user" : "postgres",
    "password" : "Am.on$sh_op"
}

@asynccontextmanager
async def get_connection():
    conn = await asyncpg.connect(**DB_CONFIG)
    try:
        yield conn
    finally:
        await conn.close()