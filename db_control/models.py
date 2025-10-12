from sqlalchemy import Column, Integer, String, TIMESTAMP, ForeignKey
from sqlalchemy.orm import relationship
from .config import Base  # configからBaseをインポート


class Product(Base):
    __tablename__ = "products"
    PRD_ID = Column(Integer, primary_key=True, autoincrement=True)
    CODE = Column(String(25), unique=True, nullable=False, index=True)
    NAME = Column(String(50), nullable=False)
    PRICE = Column(Integer, nullable=False)
    details = relationship("TransactionDetail", back_populates="product")


class Transaction(Base):
    __tablename__ = "transactions"
    TRD_ID = Column(Integer, primary_key=True, autoincrement=True)
    DATETIME = Column(TIMESTAMP, nullable=False)
    EMP_CD = Column(String(5))
    STORE_CD = Column(String(5))
    POS_NO = Column(String(3))
    TOTAL_AMT = Column(Integer)
    TTL_AMT_EX_TAX = Column(Integer)
    details = relationship("TransactionDetail", back_populates="transaction")


class TransactionDetail(Base):
    __tablename__ = "transaction_details"
    TRD_ID = Column(Integer, ForeignKey("transactions.TRD_ID"), primary_key=True)
    DTL_ID = Column(Integer, primary_key=True)
    PRD_ID = Column(Integer, ForeignKey("products.PRD_ID"), nullable=False)
    PRD_CODE = Column(String(13))
    PRD_NAME = Column(String(50))
    PRD_PRICE = Column(Integer)
    TAX_CD = Column(String(2))
    transaction = relationship("Transaction", back_populates="details")
    product = relationship("Product", back_populates="details")
