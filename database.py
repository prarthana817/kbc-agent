import mysql.connector


def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="kbc_voice_agent"
    )


def save_order(shop_name, gift, shop_no, area, landmark, pincode):
    query = """
    INSERT INTO shop_orders
    (shop_name, gift_selected, shop_no, area, landmark, pincode)
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    values = (shop_name, gift, shop_no, area, landmark, pincode)

    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(query, values)
        conn.commit()
    finally:
        cursor.close()
        conn.close()

    print("Data saved successfully")