from db_control.config import engine, Base
from db_control import models  # <<< この行を追加！

print("Creating tables for the configured database...")

# modelsモジュールをインポートすることで、
# Product, TransactionなどのクラスがBase.metadataに登録されます。
Base.metadata.create_all(bind=engine)

print("Tables created successfully.")
