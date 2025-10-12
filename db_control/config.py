import os
from dotenv import load_dotenv

load_dotenv()

# 環境変数から現在の環境を取得
APP_ENV = os.getenv("ENVIRONMENT", "development")

# 環境に応じて設定をインポート
if APP_ENV == "production":
    print("Running in production mode (MySQL)")
    from .connect_mysql import engine, SessionLocal, Base
else:
    print("Running in development mode (SQLite)")
    from .connect_sqlite import engine, SessionLocal, Base
