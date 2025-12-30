import sys
import sqlite3 as sq



conn  = sq.connect('TriDB.db')
cur = conn.cursor()

def add_node_wizard():
    day_id = input('Enter the Day ID. eg.(Day 1)\n')
    topic = input("Enter the Topic. eg.(Arrays)\n")
    desc = input(f"Enter the Description of the {topic} .eg. (Basics & Big O)\n")
    file = input("Enter the Reference File name. eg. (day1.py)\n")
    data = [day_id,topic,desc,file]
    cur.execute('''INSERT INTO nodes(
                DAY_ID,
                TOPIC,
                DESC,
                FILE_NAME)
                VALUES(?,?,?,?)''',data)
    conn.commit()

def fetch_all_nodes():

    cur.execute('SELECT * FROM NODES')

    data = cur.fetchall()

    if not data:
        print('The table is empty')
        return None
    return data


def delete_nodes():
    id = input('Enter the UNIQUE ID of that Node\n')
    #using the cursor to execute
    cur.execute('''DELETE FROM nodes WHERE ID = ?''',(id,))

    #commiting the changes
    conn.commit()
    print(f'Successfully removed the node with the ID {id}')
def admin_db():
    print('Welcome to TriDB')
    while True:
        
        choices = input(' a - ADD NEW ROW \n s - SHOW NODES \n d - Delete nodes with ID \n q - QUIT \n')
        if 'a' in choices:
            print('Add NEW NODE Wizard Activated')
            add_node_wizard()
        elif 's' in choices:
            print('Tables Contents Activated')
            show_tables()
        elif 'd' in choices:
            print('Delete Row Command Initiated')
            delete_nodes()

        elif 'q' in choices:
            print('Closing the TriDB')
            conn.close()
            break

if __name__ == '__main__':
    admin_db()







