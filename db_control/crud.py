from sqlalchemy.orm import Session
from datetime import datetime
from . import models, schemas


def get_product_by_code(db: Session, code: str):
    return db.query(models.Product).filter(models.Product.CODE == code).first()


def create_purchase(db: Session, purchase: schemas.PurchaseRequest):
    total_amount = sum(item.PRD_PRICE for item in purchase.items)

    new_transaction = models.Transaction(
        DATETIME=datetime.now(),
        # 担当者コード: リクエストに含まれていない場合、Lv2仕様のデフォルト値'9999999999'を設定
        EMP_CD=purchase.EMP_CD if purchase.EMP_CD else "9999999999",
        # --------------------------------------------------------------------
        # NOTE: Lv2仕様に基づき、店舗コードとPOS番号は現在固定値です。
        # 将来的にフロントエンドから動的に指定する場合は、以下の行をコメントアウトし、
        # その下の行のコメントアウトを解除してください。
        #
        # (現在) 固定値を設定
        STORE_CD="30",
        POS_NO="90",
        # (将来の拡張用) リクエストから値を取得する場合のコード
        # STORE_CD=purchase.STORE_CD,
        # POS_NO=purchase.POS_NO,
        # --------------------------------------------------------------------
        TOTAL_AMT=total_amount,
        TTL_AMT_EX_TAX=total_amount,  # Lv2仕様では税抜き額も同額で登録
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
