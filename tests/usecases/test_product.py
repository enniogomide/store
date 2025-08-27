from uuid import UUID

import pytest
from fastapi import HTTPException, status

from store.core.exceptions import ExceptionOnCreation, NotFoundException
from store.schemas.product import ProductOut, ProductUpdateOut
from store.usecases.product import product_usecase


@pytest.fixture(scope="session")
async def test_usecases_create_should_return_success(product_in):
    result = await product_usecase.create(body=product_in)
    assert isinstance(result, ProductOut)
    assert result.name == "Iphone 14 Pro Max"


@pytest.fixture(scope="session")
async def test_usecases_create_should_return_Exception(product_in):
    product_in.name = "12"
    with pytest.raises(ExceptionOnCreation) as err:
        await product_usecase.create(body=product_in)

    err.value.message
    assert len(err.value.message) > 0
    assert (
        "Campo: name - erro: Value error, O nome quando existir tem que estar entre 10 e 30 caracteres"
        in err.value.message[0]
    )


@pytest.fixture(scope="session")
async def test_usecases_get_should_return_success(product_inserted):
    result = await product_usecase.get(id=product_inserted.id)

    assert isinstance(result, ProductOut)
    assert result.name == "Iphone 14 Pro Max"


@pytest.fixture(scope="session")
async def test_usecases_get_should_not_found():
    with pytest.raises(NotFoundException) as err:
        await product_usecase.get(id=UUID("fce6cc37-10b9-4a8e-a8b2-977df327001b"))

    assert (
        err.value.message == "Product not found with filter:"
        " fce6cc37-10b9-4a8e-a8b2-977df327001b"
    )


@pytest.fixture(scope="session")
@pytest.mark.usefixtures("products_inserted")
async def test_usecases_query_should_return_success():
    results = await product_usecase.query(
        offset=0, limit=100, price_min=200.0, price_max=700.0
    )
    assert isinstance(results, list)
    assert len(results) > 0


@pytest.fixture(scope="session")
@pytest.mark.usefixtures("products_inserted")
async def test_usecases_query_should_return_not_found_for_criteria():
    with pytest.raises(HTTPException) as err:
        await product_usecase.query(
            offset=0, limit=100, price_min=2000.0, price_max=7000.0
        )
    assert err.value.status_code == status.HTTP_400_BAD_REQUEST
    assert err.value.detail == "There is no products for these criteria"


@pytest.fixture(scope="session")
async def test_usecases_update_should_return_success(product_up, product_inserted):
    product_up.price = "7.500"
    product_up.quantity = 20
    result = await product_usecase.update(id=product_inserted.id, body=product_up)

    assert isinstance(result, ProductUpdateOut)
    assert result.price == 7.5
    assert result.quantity == 20


@pytest.fixture(scope="session")
async def test_usecases_update_should_return_not_found(product_up, product_inserted):
    with pytest.raises(NotFoundException) as err:
        await product_usecase.update(
            id=UUID("fce6cc37-10b9-4a8e-a8b2-977df327001b"), body=product_up
        )

    assert (
        err.value.message == "Product not found with filter:"
        " fce6cc37-10b9-4a8e-a8b2-977df327001b"
    )


@pytest.fixture(scope="session")
async def test_usecases_delete_should_return_success(product_inserted):
    result = await product_usecase.delete(id=product_inserted.id)

    assert result is True


@pytest.fixture(scope="session")
async def test_usecases_delete_should_return_not_found(
    id=UUID("fce6cc37-10b9-4a8e-a8b2-977df327001b"),
):
    with pytest.raises(NotFoundException) as err:
        await product_usecase.delete(id=id)

    assert (
        err.value.message == "Product not found with filter:"
        " fce6cc37-10b9-4a8e-a8b2-977df327001b"
    )
