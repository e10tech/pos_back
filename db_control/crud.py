from sqlalchemy.orm import Session
from datetime import datetime
from . import models, schemas


def get_product_by_code(db: Session, code: str):
    return db.query(models.Product).filter(models.Product.CODE == code).first()


def create_purchase(db: Session, purchase: schemas.PurchaseRequest):
    total_amount = sum(item.PRD_PRICE for item in purchase.items)

    new_transaction = models.Transaction(
        DATETIME=datetime.now(),
        EMP_CD=purchase.EMP_CD if purchase.EMP_CD else "99999",
        STORE_CD=purchase.STORE_CD,
        POS_NO=purchase.POS_NO,
        TOTAL_AMT=total_amount,
        TTL_AMT_EX_TAX=total_amount,
    )
    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)

    for index, item in enumerate(purchase.items):
        new_detail = models.TransactionDetail(
            TRD_ID=new_transaction.TRD_ID,
            DTL_ID=index + 1,
            PRD_ID=item.PRD_ID,
            PRD_CODE=item.PRD_CODE,
            PRD_NAME=item.PRD_NAME,
            PRD_PRICE=item.PRD_PRICE,
            TAX_CD="10",
        )
        db.add(new_detail)

    db.commit()
    return new_transaction
