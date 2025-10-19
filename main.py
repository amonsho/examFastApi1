from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from categories import create_category, get_category, get_category_by_id, update_category_by_id, delete_category_by_id

app = FastAPI(debug=True, title='Category and Product Crud', description='Create Category and Product CRUD', version='1.0.0')

class CategoryCreate(BaseModel):
    name : str


class CategoryResponse(BaseModel):
    id : int
    name : str


@app.post('/create-category', response_model=CategoryResponse, summary='Create New Category')
async def create_category_endpoint(category : CategoryCreate):
    category_id = await create_category(category.name)
    return CategoryResponse(id=category_id, name=category.name)


@app.get('/get-categories', response_model=list[dict], summary='All Categories')
async def get_categories_endpoint():
    categories = await get_category()
    return categories

@app.get('/get-category/{category_id}',response_model=CategoryResponse, summary='Get Category by id')
async def get_categories_by_id_endpoint(category_id:int):
    category = await get_category_by_id(category_id)
    if not category:
        raise HTTPException(status_code=404, detail='Category not found')
    return category

@app.put('/update-category/{category_id}', response_model=CategoryResponse, summary='Update Category by id')
async def update_category_endpoint(category_id:int, category:CategoryCreate):
    updated_category = await update_category_by_id(category_id, category.name)
    if not updated_category:
        raise HTTPException(status_code=404, detail='Category not found')
    return updated_category

@app.delete('/delete-category/{category_id}', summary='Delete Category by id')
async def delete_category_endpoint(category_id:int):
    deleted_category = await delete_category_by_id(category_id)
    if not deleted_category:
        raise HTTPException(status_code=404, detail='Category not found')
    return 'Deleted successfully'



from products import create_product, get_product, get_product_by_id, update_product_by_id, delete_product_by_id

class CreateProduct(BaseModel):
    title : str
    description : str
    price : float
    category_id : int

class ResponseProduct(BaseModel):
    id : int
    title : str
    description : str
    price : float
    category_id : int


@app.post('/create-product', response_model=ResponseProduct, summary='Create New Product')
async def create_product_endpoint(product:CreateProduct):
    product_id = await create_product(product.title, product.description, product.price, product.category_id)
    return ResponseProduct(id=product_id, title=product.title, description=product.description, price=product.price, category_id=product.category_id)

@app.get('/get-products', response_model=list[dict], summary='All Products')
async def get_products_endpoint():
    products = await get_product()
    return products

@app.get('/get-product/{product_id}', response_model=ResponseProduct, summary='Get Product by id')
async def get_products_by_id_endpoint(product_id:int):
    product = await get_product_by_id(product_id)
    if not product:
        return HTTPException(status_code=404, detail='Product not found')
    return product

@app.put('/update-product/{product_id}',response_model=ResponseProduct, summary='Update Produce by id')
async def update_product_by_id_endpoint(product_id:int, product:CreateProduct):
    updated_product = await update_product_by_id(product_id, product.title, product.description, product.price, product.category_id)
    if not updated_product:
        return HTTPException(status_code=404, detail='Product not found')
    return updated_product

@app.delete('/delete-product/{product_id}', summary='Delete Product by id')
async def delete_product_by_id_endpoint(product_id:int):
    delete_product = await delete_product_by_id(product_id)
    if not delete_product:
        return HTTPException(status_code=404, detail='Product not fount')
    return 'Deleted Successfully'