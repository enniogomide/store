from decimal import Decimal

import pytest
from pydantic import ValidationError

from store.schemas.product import ProductIn
from tests.factories import product_data, product_data_missing


def test_schemas_return_sucess():
    data = product_data()

    product = ProductIn(**data)
    assert product.name == data["name"]
    assert product.quantity == data["quantity"]
    assert product.price == data["price"]
    assert product.status == data["status"]
    assert isinstance(product.name, str)
    assert isinstance(product.quantity, int)
    assert isinstance(product.price, Decimal)
    assert isinstance(product.status, bool)


@pytest.fixture(scope="session")
def test_schemas_return_raise():
    data = product_data_missing()
    with pytest.raises(ValidationError) as err:
        ProductIn.model_validate(data)

    field_required_missing = "missing" in err.value.errors()[0]["type"]
    assert field_required_missing is True
