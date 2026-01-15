from sqlalchemy.orm import Session
from core.database import engine, Question, init_db
import json

# 1. This line actually creates the 'lattice.db' file
print("Checking for database...")
init_db() 

# 2. Connect to it
session = Session(bind=engine)

# 3. Check if empty
if session.query(Question).count() > 0:
    print("Database already exists and has data.")
else:
    print("Database is empty. Seeding now...")
    
    # 4. The Data
    qs = [
        {"t": "Time Complexity of Binary Search?", "s": "DSA", "d": "Easy", "o": ["O(n)", "O(log n)", "O(1)"], "c": "O(log n)"},
        {"t": "LIFO Data Structure?", "s": "DSA", "d": "Easy", "o": ["Queue", "Stack", "Array"], "c": "Stack"},
        {"t": "Immutable Python Type?", "s": "Python", "d": "Medium", "o": ["List", "Dictionary", "Tuple"], "c": "Tuple"}
    ]

    for q in qs:
        new_q = Question(
            text=q["t"], subject=q["s"], difficulty=q["d"],
            options_json=json.dumps(q["o"]), 
            correct_option=q["c"]
        )
        session.add(new_q)

    session.commit()
    print("Success! 'lattice.db' created and populated.")

session.close()