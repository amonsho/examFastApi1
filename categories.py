from database import get_connection
import asyncpg

async def create_category(name:str):
    async with get_connection() as conn:
        try:
            category_id = await conn.fetchval(
                "INSERT INTO category(name) VALUES($1) RETURNING id",
                name
            )
            return category_id
        except asyncpg.UniqueViolationError:
            raise ValueError("category already exists")
        
async def get_category():
    async with get_connection() as conn:
        rows = await conn.fetch("SELECT * FROM category")
        return [dict(row) for row in rows]
    
async def get_category_by_id(id:int):
    async with get_connection() as conn:
        res = await conn.fetchrow("SELECT * FROM category WHERE id = $1", id)
        if res:
            return dict(res)
        return None
    
async def update_category_by_id(id:int, name:str):
    async with get_connection() as conn:
        row = await conn.fetchrow(
            "UPDATE category SET name=$1 WHERE id =$2 RETURNING id, name",
            name, id
        )
        if row:
            return dict(row)
        else:
            None

async def delete_category_by_id(id:int):
    async with get_connection() as conn:
        result = await conn.execute(
            "DELETE FROM category WHERE id=$1",
            id
        )
        return result.startswith("DELETE 1")