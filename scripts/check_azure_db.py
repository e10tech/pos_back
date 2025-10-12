# check_azure_db.py

from sqlalchemy import text
from db_control.config import engine

print("Attempting to connect to Azure DB and read data...")

try:
    # データベースに接続
    connection = engine.connect()
    print("\n✅ SUCCESS: Connection successful!")

    print("\nFetching data from 'products' table...")

    # 実行するSQLクエリ (productsテーブルの中身を全部表示)
    query = text("SELECT * FROM products")

    # クエリを実行して結果を取得
    result = connection.execute(query)

    # 取得したデータを1行ずつ取り出して表示
    rows = result.fetchall()

    if rows:
        print("✅ SUCCESS: Found the following data in 'products' table:")
        # 取得したデータを表示
        for row in rows:
            # row[0]はPRD_ID, row[1]はCODE, row[2]はNAME, row[3]はPRICE
            print(f"  - ID: {row[0]}, CODE: {row[1]}, NAME: {row[2]}, PRICE: {row[3]}")
    else:
        print("🟡 NOTE: The 'products' table exists, but it is currently empty.")

    # 接続を閉じる
    connection.close()
    print("\nVerification complete. Connection closed.")

except Exception as e:
    print(f"\n❌ FAILED: An error occurred.")
    print(f"   Error details: {e}")
    print(
        f"\n   Is the 'products' table created? If the error is 'Table ... doesn't exist', please run 'python -m db_control.create_tables' first."
    )
