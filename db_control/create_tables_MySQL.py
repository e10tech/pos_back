from db_control.connect_MySQL import engine
from db_control.mymodels_MySQL import Base

# すべてのテーブルを作成
Base.metadata.create_all(engine)
print("テーブル作成完了")
