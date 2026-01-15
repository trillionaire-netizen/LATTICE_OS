import sys
import sqlite3 as sq



'''                 THE ARCHITECT'''
def add_node_wizard():
    
    conn  = sq.connect('TriDB.db')
    cur = conn.cursor()
    while True:
        day_id = input('Enter the Day ID. eg.(Day 1)\n').capitalize()
        try:
            day = day_id.split()
            if len(day)!=2:
                raise ValueError('Must be 2 Values eg. Day 2\n')
            if day[0] != 'Day':
                raise ValueError("Must start with Day\n")
            day_num = int(day[1])
            break
        except ValueError as e:
            print("❌ Invalid Format! Please use 'Day X' (e.g. Day 5).")

            
            
            
    topic = input("Enter the Topic. eg.(Arrays)\n").title()
    desc = input(f"Enter the Description of the {topic} .eg. (Basics & Big O)\n").title()
    file = input("Enter the Reference File name. eg. (day1.py)\n").lower()
    data = [day_id,topic,desc,file]
   
    while True:
        print('Do you want to affirm the below update?\n',data)
        choices = input('[y or n]').lower()
        if 'y' in choices:
            cur.execute('''INSERT INTO nodes(
               DAY_ID,
               TOPIC,
               DESC,
               FILE_NAME)
               VALUES(?,?,?,?)''',data)
    
            conn.commit()
            print(f'The data: {data} successfully added to the Database')
            conn.close()
            break
        else:
            print(f'Reverting the changes\n closing the Database')
            conn.close()
            break

def fetch_all_nodes():
    conn  = sq.connect('TriDB.db')
    cur = conn.cursor()

    cur.execute('SELECT * FROM NODES')

    data = cur.fetchall()
    

    if not data:
        print('The table is empty')
        return None

    conn.close()
    return data

# TO DELETE A NODE
def delete_nodes():
    conn  = sq.connect('TriDB.db')
    cur = conn.cursor()
    id = input('Enter the UNIQUE ID of that Node\n')
    #using the cursor to execute
    cur.execute('''DELETE FROM nodes WHERE ID = ?''',(id,))

    #commiting the changes
    conn.commit()
    print(f'Successfully removed the node with the ID {id}')
    conn.close()


#TO MARK A DAY COMPLETED OR NOT
def mark():
    conn = sq.connect('TriDB.db')
    cur = conn.cursor()
    while True:
        day_id = input('Enter the Day ID. eg.(Day 1)\n (Type c to close)\n').capitalize()
        if 'C' in day_id:
            break
        try:
            day = day_id.split()
            if len(day)!=2:
                raise ValueError('Must be 2 Values eg. Day 2\n')
            if day[0] != 'Day':
                raise ValueError("Must start with Day\n")
            day_num = int(day[1])
            break
        except ValueError as e:
            print("❌ Invalid Format! Please use 'Day X' (e.g. Day 5).")
    try:
        cur.execute('SELECT * FROM nodes WHERE DAY_ID = ?',[day_id])
        data = cur.fetchall()
        if not data :#if zero rows found it does not exist in the database
            raise ValueError(f'The Day {day_id} does not exist in the database')
        status = data[0][5]
        if status ==1:
            raise Exception(f'The {day_id} is already marked completed')
        
        cur.execute('UPDATE NODES SET STATUS = 1 WHERE DAY_ID = ?',[day_id])
         
        conn.commit()
        print(f'{data[0][1]} is successfully marked completed ')
    except ValueError as e:
        print(e)
    except Exception as e:
        print(e)
        x = input('Would you like to mark it uncomplete?\n [y or n]').lower()
        while True:
            if 'y' in x:
                cur.execute('''UPDATE NODES SET STATUS = 0 WHERE DAY_ID = ?''',[day_id])
                conn.commit()
                print('Successfully marked it incomplete')
                break
            else:
                break

    
    conn.close()

#TO ADD THE RELATED TOPICS 
def add_related_topics(day):
    topics = input('Enter the Related DAY_ID eg.Day 1,Day 2')
    clean = [x.strip().capitalize() for x in topics.split(',')]
    final = ', '.join(clean)
    conn = sq.connect('TriDB.db')
    cur = conn.cursor()
    try:
        cur.execute('''UPDATE nodes SET RELATED_TOPS = ? WHERE DAY_ID = ? ''',(final,day))
        conn.commit()
        conn.close()
        #we have to implement what if we wanna modify the related part
    except Exception as e:
        print(e)


#find a node 
def find_node():
    conn = sq.connect('TriDB.db')
    cur = conn.cursor()
    x = input('You wanna find node using \n DAY ID=day, TOPICS=topics').lower()
    while True:
        if x == 'day':
                while True:
                    day_id = input('Enter the Day ID. eg.(Day 1)\n (Type c to close)\n').capitalize()
                    if 'C' in day_id:
                        break
                    try:
                        day = day_id.split()
                        if len(day)!=2:
                            raise ValueError('Must be 2 Values eg. Day 2\n')
                        if day[0] != 'Day':
                            raise ValueError("Must start with Day\n")
                        day_num = int(day[1])
                        break
                    except ValueError as e:
                        print("❌ Invalid Format! Please use 'Day X' (e.g. Day 5).")
                    cur.execute('SELECT * FROM NODES WHERE DAY_ID = ?',(day_id.capitalize()))
                    break
        elif x == 'topics':
            topics= input('Enter the topic eg.Arrays').title()
            cur.execute('SELECT * FROM NODES WHERE TOPIC = ?',[topics])
            break
    data = cur.fetchall()
    return data

'''             THE MAJOR SOFTWARE'''
def admin_db(day_id):
    print('Welcome to TriDB')
    while True:
        
        choices = input(' a - ADD NEW NODE \n s - SHOW NODES \n d - Delete NODE with ID \n q - QUIT \n m - Mark Completed\n').lower()
        if 'a' in choices:
            print('Add NEW NODE Wizard Activated')
            add_node_wizard()
        elif 's' in choices:
            print('Tables Contents Activated:')
            data = fetch_all_nodes()
            if not data:
                continue
            for row in data:
                print(f'''The Id is {row[0]} the Day is {row[1]} : {row[2]} \n Description given : {row[3]} \n The Attachment : {row[4]} \n Status : {row[5]}, \nRelated: {row[6]}''')

        elif 'd' in choices:
            print('Delete Row Command Initiated')
            delete_nodes()

        elif 'm' in choices:
            mark()
        elif 'r' in choices:
            add_related_topics(day_id)
        elif 'q' in choices:
            print('Closing the TriDB')
            break
        elif 'x' in choices:
            x = input('Enter the Query To Implement on the table \n[Warning use this only for DDL(DATA DEFINITION LANGUAGE)]\n')
            conn = sq.connect('TriDB.db')
            cur = conn.cursor()
            try:
                cur.execute(x)
                print(f'The following Query {x} is implemented successfully')
                conn.commit()
            except sq.OperationalError:
                print('Some Error occured Try again')
            conn.close()
if __name__ == '__main__':
    admin_db('Day 1')