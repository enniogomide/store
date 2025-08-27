from typing import List, Optional

from fastapi import (
    APIRouter,
    Body,
    Depends,
    HTTPException,
    Path,
    Query,
    status,
)
from pydantic import UUID4

from store.core.exceptions import ExceptionOnCreation, NotFoundException
from store.schemas.product import ProductIn, ProductOut
from store.usecases.product import (
    ProductUpdate,
    ProductUpdateOut,
    ProductUsecase,
)

router = APIRouter(tags=["products"])


@router.post(path="/",
             summary="Criar um novo produto",
             status_code=status.HTTP_201_CREATED
)
async def post(
    body: ProductIn = Body(...), usecase: ProductUsecase = Depends()
) -> ProductOut:
    try:
        return await usecase.create(body=body)
    except ExceptionOnCreation as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=exc.message)


@router.get(path="/{id}",
            summary="Pesquisar um produto pelo ID (uuid)",
            status_code=status.HTTP_200_OK
)
async def get(
    id: UUID4 = Path(alias="id"), usecase: ProductUsecase = Depends()
) -> ProductOut:
    try:
        return await usecase.get(id=id)
    except NotFoundException as exception:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=exception.message
        )


@router.get(
    path="/",
    summary="Lista todos os produtos (paginação e filtros)",
    status_code=status.HTTP_200_OK,
    response_model=list[ProductOut],
)
async def query(
    usecase: ProductUsecase = Depends(),
    offset: int = 0,
    limit: int = 100,
    price_min: Optional[float] = Query(
        None, Description="Menor preço do produto a filtrar"
    ),
    price_max: Optional[float] = Query(
        None, Description="Maior preço do produto a filtrar"
    ),
) -> List[ProductOut]:
    return await usecase.query(offset, limit, price_min, price_max)


@router.patch(path="/{id}",
              summary="Atualizar produto. Informar id (uuid)",
              status_code=status.HTTP_200_OK
)
async def patch(
    id: UUID4 = Path(alias="id"),
    body: ProductUpdate = Body(...),
    usecase: ProductUsecase = Depends(),
) -> ProductUpdateOut:
    try:
        return await usecase.update(id=id, body=body)
    except NotFoundException as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=exc.message)


@router.delete(path="/{id}",
               summary="Excluir um produto. Informar id (uuid)",
               status_code=status.HTTP_204_NO_CONTENT)
async def delete(
    id: UUID4 = Path(alias="id"), usecase: ProductUsecase = Depends()
) -> None:
    try:
        await usecase.delete(id=id)
    except NotFoundException as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=exc.message)
