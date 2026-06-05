from database.db import get_connection

def is_new_business(business_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT business_id FROM businesses WHERE business_id=%s",
        (business_id,)
    )

    result = cursor.fetchone()

    conn.close()

    return result is None