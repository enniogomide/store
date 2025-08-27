import json
from typing import List
from uuid import UUID

import pytest
from fastapi import status

from tests.factories import product_data


@pytest.fixture(scope="session")
async def test_controller_create_should_return_success(client, products_url):
    response = await client.post(products_url, json=product_data())

    content = response.json()

    del content["created_at"]
    del content["updated_at"]
    del content["id"]

    assert response.status_code == status.HTTP_201_CREATED
    assert content == {
        "name": "Iphone 14 Pro Max",
        "quantity": 10,
        "price": "8.5",
        "status": True,
    }


@pytest.fixture(scope="session")
async def test_controller_create_should_return_error_on_creation(client, products_url):
    dados = product_data()
    dados["name"] = "12"
    response = await client.post(products_url, json=dados)

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "Campo: name - erro: Value error, O nome quando existir"
    " tem que estar entre 10 e 30 caracteres" in response.json()["detail"]


@pytest.fixture(scope="session")
async def test_controller_get_should_return_success(
    client, products_url, product_inserted
):
    response = await client.get(f"{products_url}{product_inserted.id}")

    assert response.status_code == status.HTTP_200_OK

    content = response.json()
    del content["created_at"]
    del content["updated_at"]

    assert content == {
        "id": str(product_inserted.id),
        "name": "Iphone 14 Pro Max",
        "quantity": 10,
        "price": "8.5",
        "status": True,
    }


@pytest.fixture(scope="session")
@pytest.mark.asyncio
async def test_controller_get_should_return_not_found(client, products_url):
    id: UUID = "fce6cc37-10b9-4a8e-a8b2-977df327001b"
    response = await client.get(f"{products_url}{id}")

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert (
        response.json()["detail"] == "Product not found with filter:"
        " fce6cc37-10b9-4a8e-a8b2-977df327001b"
    )


@pytest.fixture(scope="session")
@pytest.mark.usefixtures("products_inserted")
async def test_controller_get_query_should_return_success(
    client,
    products_url,
):
    response = await client.get(f"{products_url}")
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), List)
    assert len(response.json()) > 4


@pytest.fixture(scope="session")
@pytest.mark.usefixtures("products_inserted")
async def test_controller_get_query_should_return_two_products_on_pagination(
    client, products_url
):
    response = await client.get(f"{products_url}?offset=0&limit=2")
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), List)
    assert len(response.json()) == 2


@pytest.fixture(scope="session")
@pytest.mark.usefixtures("products_inserted")
async def test_controller_get_query_should_return_limited_by_price(
    client, products_url
):
    response = await client.get(
        f"{products_url}?offset=0&limit=100&price_min=200.0&price_max=600.0"
    )
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), List)
    assert len(response.json()) == 2


@pytest.fixture(scope="session")
@pytest.mark.usefixtures("products_inserted")
async def test_controller_get_query_should_return_no_products_because_of_price_limit(
    client, products_url
):
    response = await client.get(
        f"{products_url}?offset=0&limit=100&price_min=10000.0&price_max=12000.0"
    )
    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert response.json()["detail"] == "There is no products for these criteria"


@pytest.fixture(scope="session")
async def test_controller_patch_should_return_success(
    client, products_url, product_inserted, product_up
):
    product_up.price = "6.500"
    product_up.quantity = 40

    data_to_update = json.loads(product_up.json())

    response = await client.patch(
        f"{products_url}{product_inserted.id}",
        json=data_to_update,
    )

    content = response.json()

    del content["created_at"]
    del content["updated_at"]

    assert response.status_code == status.HTTP_200_OK
    assert content == {
        "id": str(product_inserted.id),
        "name": "Iphone 14 Pro Max",
        "quantity": 40,
        "price": "6.500",
        "status": True,
    }


@pytest.fixture(scope="session")
async def test_controller_patch_should_return_not_found(
    client, products_url, product_inserted, product_up
):
    product_up.price = "6.500"
    product_up.quantity = 40

    data_to_update = json.loads(product_up.json())

    response = await client.patch(
        f"{products_url}fce6cc37-10b9-4a8e-a8b2-977df327001b",
        json=data_to_update,
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {
        "detail": "Product not found with filter:"
        " fce6cc37-10b9-4a8e-a8b2-977df327001b"
    }


@pytest.fixture(scope="session")
async def test_controller_delete_should_return_no_content(
    client, products_url, product_inserted
):
    response = await client.delete(f"{products_url}{product_inserted.id}")

    assert response.status_code == status.HTTP_204_NO_CONTENT


@pytest.fixture(scope="session")
async def test_controller_delete_should_return_not_found(client, products_url):
    response = await client.delete(
        f"{products_url}fce6cc37-10b9-4a8e-a8b2-977df327001b"
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {
        "detail": "Product not found with filter:"
        " fce6cc37-10b9-4a8e-a8b2-977df327001b"
    }
