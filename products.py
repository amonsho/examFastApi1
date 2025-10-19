from database import get_connection
import asyncpg

async def create_product(title:str, description:str, price:float, category_id:int):
    async with get_connection() as conn:
        try:
            product = await conn.fetchval(
                "INSERT INTO product(title, description, price, category_id) VALUES($1, $2, $3, $4) RETURNING id",
                title, description, price, category_id
            )
            return product
        except asyncpg.UniqueViolationError:
            raise ValueError("Product already exists")
        
async def get_product():
    async with get_connection() as conn:
        rows = await conn.fetch("SELECT * FROM product")
        return [dict(row) for row in rows]
    
async def get_product_by_id(id:int):
    async with get_connection() as conn:
        res = await conn.fetchrow("SELECT * FROM product WHERE id=$1 ",id)
        if res:
            return dict(res)
        else:
            None

async def update_product_by_id(id:int, title:str, description:str, price:float, category_id:int):
    async with get_connection() as conn:
        row = await conn.fetchrow(
            """
            UPDATE product SET title=$1, description=$2, price=$3, category_id=$4 WHERE id=$5 
            RETURNING id, title, description, price, category_id
            """,
            title, description, price, category_id, id
        )
        if row:
            return dict(row)
        else:
            None

async def delete_product_by_id(id:int):
    async with get_connection() as conn:
        result = await conn.execute("DELETE FROM product WHERE id=$1",id)
        return result.startswith("DELETE 1")