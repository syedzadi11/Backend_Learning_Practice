import sqlite3

#create database connection
conn = sqlite3.connect('test.db')
print('opened successfully')

# ----------create table----------
command = """
    create table todo(
    id int,
    task text,
    date text,
    status text
)
"""
conn.execute(command)
print('table create successfully')

#------------insert data-----------
command = "insert into todo(id, task, date, status) values(1, 'study', '25-12-11', 'done')"
conn.execute(command)
conn.commit()
print('data insert successfully')

#-----------update data-------------
command = "update todo set task = 'cyber security' where id = 1"
conn.execute(command)
conn.commit()

print('total changes:', conn.total_changes)

#-----------select data--------------
result = conn.execute('select * from todo')
for row in result:
    print(row)

#-----------delete data--------------
command = "delete from todo where id = 1"
conn.execute(command)
conn.commit()

print('total changes:', conn.total_changes)

result = conn.execute('select * from todo')
for row in result:
    print(row)
    