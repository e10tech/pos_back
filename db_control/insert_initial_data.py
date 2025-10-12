from db_control.config import SessionLocal
from db_control.models import Product

# データベースに投入する初期商品のリスト
initial_products = [
    {
        "CODE": "4902468227165",
        "NAME": "DETクリア ブライト&ピール ピーリングジェリー シートマスク",
        "PRICE": 800,
    },
    {
        "CODE": "4902468226045",
        "NAME": "DETクリア ブライト&ピール ピーリングジェリー <フルーティ>",
        "PRICE": 1200,
    },
    {
        "CODE": "4902468226052",
        "NAME": "DETクリア ブライト&ピール ピーリングジェリー <ミックスベリーの香り>",
        "PRICE": 1200,
    },
    {
        "CODE": "4902468226106",
        "NAME": "DETクリア ブライト&ピール ピーリングジェリー <無香料タイプ>",
        "PRICE": 1200,
    },
]


def insert_data():
    """初期データをデータベースに投入する関数"""

    # config.pyで設定されたデータベースへのセッションを開始
    db = SessionLocal()

    try:
        print("Inserting initial product data...")

        for prod_data in initial_products:
            # 既に同じCODEの商品が登録されていないか確認
            exists = db.query(Product).filter(Product.CODE == prod_data["CODE"]).first()

            if not exists:
                # 存在しない場合のみ、新しい商品として追加
                new_product = Product(**prod_data)
                db.add(new_product)
            else:
                # 既に存在する場合はスキップする
                print(
                    f"Product with CODE {prod_data['CODE']} already exists. Skipping."
                )

        # データベースに変更をコミット（保存）
        db.commit()
        print("Initial data inserted successfully.")

    except Exception as e:
        # エラーが発生した場合は、変更をロールバック（取り消し）
        print(f"An error occurred: {e}")
        db.rollback()

    finally:
        # 処理が終了したら、必ずセッションを閉じる
        db.close()


if __name__ == "__main__":
    # このスクリプトが直接実行された場合に、insert_data関数を呼び出す
    # 実行コマンド: python -m db_control.insert_initial_data
    insert_data()
