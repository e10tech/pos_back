from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from db_control import crud, schemas, config
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

# --- CORS設定を追加 ---
# アクセスを許可するオリジン（フロントエンドのURL）のリスト
origins = [
    "https://localhost:3000",  # Next.js (HTTPS)
    "http://localhost:3000",  # Next.js (HTTP, 念のため)
    "https://app-002-gen10-step3-1-node-oshima32.azurewebsites.net",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # originsリストで指定したオリジンからのアクセスを許可
    allow_credentials=True,
    allow_methods=["*"],  # すべてのHTTPメソッドを許可 (GET, POSTなど)
    allow_headers=["*"],  # すべてのHTTPヘッダーを許可
)


# データベースセッションを取得するための依存関係
def get_db():
    db = config.SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
async def read_root():
    return {"message": "POS API is running"}


# 1. 商品マスタ検索API
@app.get("/products/{code}", response_model=schemas.Product)
def read_product(code: str, db: Session = Depends(get_db)):
    db_product = crud.get_product_by_code(db, code=code)
    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return db_product


# 2. 購入API
@app.post("/purchase/", response_model=schemas.PurchaseResponse)
def purchase_items(
    purchase_request: schemas.PurchaseRequest, db: Session = Depends(get_db)
):
    try:
        transaction = crud.create_purchase(db, purchase=purchase_request)
        return schemas.PurchaseResponse(
            success=True,
            transaction_id=transaction.TRD_ID,
            total_amount=transaction.TOTAL_AMT,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Purchase failed: {str(e)}")
