from database import get_connection
import asyncio

async def main():
    async with get_connection() as conn:
        await conn.execute("""
        CREATE TABLE IF NOT EXISTS category(
                id SERIAL PRIMARY KEY,
                name VARCHAR(20)          
            );
        CREATE TABLE IF NOT EXISTS product(
                id SERIAL PRIMARY KEY,
                title VARCHAR(200) NOT NULL,
                description VARCHAR(200) NOT NULL,
                price FLOAT NOT NULL,
                category_id INT REFERENCES category(id) ON DELETE CASCADE
            )
    """)
        print("Tables created successfully.")        


asyncio.run(main())