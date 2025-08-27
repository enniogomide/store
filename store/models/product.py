from pydantic import validator

from store.models.base import CreateBaseModel
from store.schemas.product import ProductIn


class ProductModel(ProductIn, CreateBaseModel):
    ...

    @validator("name")
    def validate_name(cls, name):
        if len(name) < 10 or len(name) > 30:
            raise ValueError(
                "O nome quando existir tem que estar entre 10 e 30 caracteres"
            )
        return name
