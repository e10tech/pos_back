from pydantic import BaseModel
from typing import List, Optional


class ProductBase(BaseModel):
    CODE: str
    NAME: str
    PRICE: int


class Product(ProductBase):
    PRD_ID: int

    class Config:
        orm_mode = True


class PurchaseItem(BaseModel):
    PRD_ID: int
    PRD_CODE: str
    PRD_NAME: str
    PRD_PRICE: int


class PurchaseRequest(BaseModel):
    EMP_CD: Optional[str] = None
    STORE_CD: str = "00001"
    POS_NO: str = "001"
    items: List[PurchaseItem]


class PurchaseResponse(BaseModel):
    success: bool
    transaction_id: int
    total_amount: int
