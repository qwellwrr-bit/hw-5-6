import sqlite3
from config import path_db
from db import queries

def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.create_table)
    conn.commit()
    conn.close()
def add_buy_db(buy):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.insert_buy, (buy,))
    buy_id = cursor.lastrowid
    conn.close()
    return buy_id
def get_buy(filter_type=None):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    
    if filter_type == 'all':
        cursor.execute(queries.select_buy)
    elif filter_type == 'uncompleted':
        cursor.execute(queries.select_buy_uncompleted)
    elif filter_type == 'completed':
        cursor.execute(queries.select_buy_completed)
    buy = cursor.fetchall()
    conn.close()
    return buy
def update_buy(buy_id, new_buy=None, completed=None):
    conn = sqlite3.connect(path_db)
    cursor =conn.cursor()

    if new_buy is not None:
        cursor.execute(queries.update_buy, (new_buy,  buy_id))

    if completed is not None:
        cursor.execute("UPDATE buy SET completed = ? WHERE id = ?", (completed, buy_id))
    conn.commit()
    conn.close()

def delete_buy(buy_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    cursor.execute(queries.delete_buy, (buy_id,))
    conn.commit()
    conn.close()

    
