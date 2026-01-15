from fastapi import FastAPI,Request,Form
from datetime import date
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel as bm
from modules.AIRmaker.logic import generate_response as gr, check_answer, UserAns

app = FastAPI(title = 'Lattice OS')
templates = Jinja2Templates(directory = 'templates' )



class ProjectNode(bm):
    id : int
    name : str
    category : str
    status : str
    path : str
    date : date

lattice_registry = [ProjectNode(id = 1,name = 'DSA Tracker', category = 'python', status = 'Done', path = '/modules/dsa_tracker',date = date(2025,12,20)),
                    ProjectNode(id = 2,name = 'AIRmaker', category = 'Question Bank', status = 'Pending', path = '/modules/AIRmaker',date = date(2026,1,1)),
                    ProjectNode(id = 3,name='Rust Engine',category = 'Rust',status = 'Pending',path = '/modules/Rust_engine',date = date(2026,1,7))]

@app.get("/")
def health_check():
    return {'System': "Lattice", "status": "online"}
@app.get("/dashboard")
def get_dashboard(request: Request): # Needs 'request' to work
    return templates.TemplateResponse(
        request=request, 
        name="dashboard.html", 
        context={
            "request": request, 
            "projects": lattice_registry, # Sending your list to the HTML
            "today_date": date.today()    # Sending today's date
        }
    )
@app.get('/AIRmaker/ask')
def AIRmaker():
    return {'AI response' : gr()}
@app.post('/AIRmaker/ask')
def check(check : UserAns):
    #check is an object version of class userans
    return check_answer(check)
#quiz part
@app.get('/AIRmaker/quiz')
def quiz(request : Request):
    response_q = gr()

    return templates.TemplateResponse(
        request = request,
        name = 'quiz.html',
        context = {
            'question':response_q
            }
        )
@app.post('/AIRmaker/result')
def result(request : Request,question_id : int = Form(...),selected_option : str = Form(...)):
    submission = UserAns(question_id = question_id,selected_option = selected_option)
    grade = check_answer(submission)

    return templates.TemplateResponse(
        request = request,
        name = 'result.html',
        context = {
            'request' : request,
            'result' : grade
        }
    )
