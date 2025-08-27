from datetime import datetime, timezone
from typing import List
from uuid import UUID

import pymongo
from fastapi import HTTPException, status
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from pydantic import ValidationError

from store.core.exceptions import ExceptionOnCreation, NotFoundException
from store.db.mongo import db_client
from store.models.product import ProductModel
from store.schemas.product import (
    ProductIn,
    ProductOut,
    ProductUpdate,
    ProductUpdateOut,
)


class ProductUsecase:
    def __init__(self) -> None:
        self.client: AsyncIOMotorClient = db_client.get()
        self.database: AsyncIOMotorDatabase = self.client.get_database()
        self.collection = self.database.get_collection("products")

    async def create(self, body: ProductIn) -> ProductOut:
        try:
            product_model = ProductModel(**body.model_dump())
        except ValidationError as err:
            erros = err.errors()
            mensagem = []
            for erro in erros:
                mensagem.append("Campo: " + erro["loc"][0] + " - erro: " + erro["msg"])
            raise ExceptionOnCreation(message=mensagem)
            # raise ExceptionOnCreation(message=err)

        if product_model.created_at is None:
            product_model.created_at = product_model.updated_at

        await self.collection.insert_one(product_model.model_dump())

        return ProductOut(**product_model.model_dump())

    async def get(self, id: UUID) -> ProductOut:
        result = await self.collection.find_one({"id": id})

        if not result:
            raise NotFoundException(message=f"Product not found with filter: {id}")

        return ProductOut(**result)

    async def query(self, offset, limit, price_min, price_max) -> List[ProductOut]:
        products = self.collection.find(skip=offset, limit=limit)
        products: list[ProductOut] = [
            ProductOut(**item)
            async for item in self.collection.find(
                skip=offset,
                limit=limit,
            )
        ]
        selected_products: list[ProductOut] = []
        if price_max:
            for product in products:
                if (float(product.price) >= float(price_min)) and (
                    float(product.price) <= float(price_max)
                ):
                    selected_products.append(product)
        else:
            selected_products = products

        if selected_products == []:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="There is no products for these criteria",
                headers={"X-Error": "No itens found for these criteria"},
            )

        return selected_products

    async def update(self, id: UUID, body: ProductUpdate) -> ProductUpdateOut:
        product = await self.collection.find_one({"id": id})
        if not product:
            raise NotFoundException(message=f"Product not found with filter: {id}")

        body.updated_at = datetime.now(timezone.utc)
        result = await self.collection.find_one_and_update(
            filter={"id": id},
            update={"$set": body.model_dump(exclude_none=True)},
            return_document=pymongo.ReturnDocument.AFTER,
        )
        return ProductUpdateOut(**result)

    async def delete(self, id: UUID) -> bool:
        product = await self.collection.find_one({"id": id})
        if not product:
            raise NotFoundException(message=f"Product not found with filter: {id}")

        result = await self.collection.delete_one({"id": id})

        return True if result.deleted_count > 0 else False


product_usecase = ProductUsecase()
