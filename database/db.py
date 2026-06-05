import mysql.connector
from config.config import *

def get_connection():

    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )


def save_business(data):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
INSERT IGNORE INTO businesses
(
 business_id,
 place_id,
 name,
 address,
 phone,
 website,
 rating,
 reviews,
 postcode,
 category
)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""

    cursor.execute(query, data)
    conn.commit()
    conn.close()