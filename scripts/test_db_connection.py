# test_db_connection.py

print("Attempting to connect to the database configured in .env...")

try:
    # config.py を通じて、.envに基づいたデータベースエンジンを読み込む
    from db_control.config import engine

    # 実際にデータベースに接続を試みる
    connection = engine.connect()

    print("\n✅ SUCCESS: Connection to the database was successful!")
    print(f"   Database Dialect: {engine.name}")

    # 接続を閉じる
    connection.close()
    print("   Connection closed.")

except Exception as e:
    print("\n❌ FAILED: Could not connect to the database.")
    print("   Please check the following:")
    print("   1. Are all environment variables in .env correct (HOST, USER, PW, etc.)?")
    print("   2. Is the SSL certificate file (.pem) in the correct location?")
    print(
        "   3. Is your current IP address allowed by the Azure database firewall rules?"
    )
    print(f"\n   Error details: {e}")
