from pydantic import BaseModel as bm
from sqlalchemy.sql.expression import func
from core.database import SessionLocal, Question,QuizSession,QuizAnswer
import json

class UserAns(bm):
    question_id : int
    selected_option : str
class grade(bm):
    result : int
    correct_answer : str
    mistake_count_now : int

def generate_response(session_id: int):
    db = SessionLocal()
    
    # NEW LOGIC: Find the first question in this session that is NOT answered yet
    # We look at the QuizAnswer table we just seeded
    next_q = db.query(QuizAnswer).filter(
        QuizAnswer.session_id == session_id,
        QuizAnswer.user_choice == None # Unanswered
    ).first()
    
    if not next_q:
        db.close()
        return None # Exam Finished!
        
    # Get the actual text for this question ID
    q_details = db.query(Question).filter(Question.id == next_q.question_id).first()
    db.close()
    
    return {
        "id": q_details.id, 
        "question": q_details.text, 
        "options": json.loads(q_details.options_json)
    }
def start_exam(exam_type:str):
    db = SessionLocal()
    questions_to_load = []

    if exam_type.lower() in 'neet':
        subjects = ['Biology','Chemistry','Physics']
        for sub in subjects:
            count = 90 if sub == 'Biology' else 45
            questions = db.query(Question).filter(Question.subject == sub).order_by(func.random()).limit(count).all()
            questions_to_load.extend(questions)
            
    elif exam_type.lower() in 'jee':
        subjects = ['Math','Chemistry','Physics']
        count = 30
        for sub in subjects:
            questions  = db.query(Question).filter(Question.subject == sub).order_by(func.random()).limit(count).all()
            questions_to_load.extend(questions)
    new_session = QuizSession(total_target=len(questions_to_load))
    db.add(new_session) 
    db.commit()
    
    # 3. Refresh to get the ID that the database just generated
    db.refresh(new_session)
    session_id = new_session.id
    new_session = QuizSession(total_target=len(questions_to_load), session_type=exam_type)
    db.add(new_session)
    db.commit()
    db.refresh(new_session)

    # --- THE CRITICAL FIX ---
    # We create the rows so the system knows THESE are the 180 questions for THIS session.
    exam_paper = []
    for q in questions_to_load:
        exam_paper.append(QuizAnswer(
            session_id=new_session.id,
            question_id=q.id,
            user_choice=None # Unanswered
        ))
    
    db.add_all(exam_paper)
    db.commit()
    # ------------------------

    return {"session_id": new_session.id}
    db.close()
        
def check_answer(submit : UserAns):
    for q in question_bank:
        if q['id'] == submit.question_id:
            if submit.selected_option == q['correct_answer']:
                return {'result' : 'Correct', 'marks awarded' : 4}
            else: 
                return {'result': 'Wrong', 'Correct answer' : q['correct_answer']}
    return {'error' : 'Question Id not found'}

# The "MCQ" Question Bank

question_bank = [
    {
        "id": 101,
        "subject": "Physics",
        "topic": "Rotational Motion",
        "question": "A wheel of radius 2m rotates with uniform angular acceleration of 4 rad/s². What is the tangential acceleration?",
        "options": [
            "2 m/s²",
            "4 m/s²",
            "8 m/s²",
            "16 m/s²"
        ],
        "correct_answer": "8 m/s²",
        "difficulty": "Easy"
    },
    {
        "id": 102,
        "subject": "Chemistry",
        "topic": "Atomic Structure",
        "question": "Which of the following sets of quantum numbers is NOT possible?",
        "options": [
            "n=3, l=2, m=-2, s=+1/2",
            "n=4, l=0, m=0, s=-1/2",
            "n=3, l=2, m=-3, s=+1/2",
            "n=5, l=3, m=0, s=+1/2"
        ],
        "correct_answer": "n=3, l=2, m=-3, s=+1/2",
        "difficulty": "Medium"
    },
    {
        "id": 103,
        "subject": "Biology",
        "topic": "Genetics",
        "question": "In a dihybrid cross, the F2 phenotypic ratio is:",
        "options": [
            "1:2:1",
            "3:1",
            "9:3:3:1",
            "9:7"
        ],
        "correct_answer": "9:3:3:1",
        "difficulty": "Easy"
    }
]

