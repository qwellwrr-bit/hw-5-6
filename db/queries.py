create_table = """CREATE TABLE IF NOT EXISTS buy(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   buy TEXT NOT NULL,
                   completed INTEGER DEFAULT 0
                   )"""

#CRUD - CREATE- READ - UPDATE - DELETE

insert_buy= "INSERT INTO buy (buy) VALUES (?)"

select_buy = "SELECT id, buy, completed FROM buy"

select_buy_completed = 'SELECT id, buy, completed FROM buy  WHERE completed = 1'
select_buy_uncompleted = 'SELECT id, buy, completed FROM buy WHERE completed = 0'

update_buy = " UPDATE buy SET buy = ? WHERE = id ?"

delete_buy = "DELETE FROM buy WHERE id = ?"

