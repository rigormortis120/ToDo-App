from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.orm import relationship
from flask_login import UserMixin, login_user, LoginManager, login_required, current_user, logout_user


from datetime import datetime
import asyncio


app=Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"]= "sqlite:///tasks.db"
db=SQLAlchemy(app)
login_manager=LoginManager()
login_manager.init_app(app)

app.config['SECRET_KEY'] = 'RANDOM-KEY-HERE'

@login_manager.user_loader
def load_user(user_id):
    # return User.query.get(int(user_id))
    return db.session.get(User, int(user_id))


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(1000))
    password = db.Column(db.String(100))
    

class Tasks(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(250), unique=True, nullable=False)
    author=db.Column(db.String(10), nullable=False)
    done=db.Column(db.Boolean, nullable=False)
    postTime=db.Column(db.String(4), nullable=False)
    postDate=db.Column(db.String(4), nullable=False)
    endTime=db.Column(db.String(4), nullable=True)
    endDate=db.Column(db.String(10), nullable=True)
    priority=db.Column(db.Integer, nullable=False, default=3)
    


with app.app_context():
    db.create_all()




def format_date(date):
    if not date:
        return ""
    date=date.split("-")
    return (date[2]+"."+date[1]+"."+date[0])

app.jinja_env.globals.update(format_date=format_date)

@app.route('/')
def home():
    all_todos=Tasks.query.order_by(Tasks.id.desc()).all()
    return render_template('index.html',tasks=all_todos, logged_in=current_user.is_authenticated, current_user=current_user.name if current_user.is_authenticated else None)


@app.route('/add',methods=["POST"])
def add():
        
        # GET TIME AND DATE
        
        currentTime=str(datetime.now().hour)+":"+str(f"{datetime.now().minute:02d}")
        currentDate=str(datetime.now().day)+"."+str(f"{datetime.now().month:02d}")

        if request.form["modal-time"]!="":
            fixTime=request.form["modal-time"].split(":")
            fixTime=fixTime[0]+fixTime[1]
        else:
            fixTime=""



        new_todo=Tasks(
            name=request.form["modal-text"],
            author=request.form["modal-author"],
            done=False,
            postTime=currentTime,
            postDate=currentDate,
            endDate=request.form["modal-date"],
            endTime=fixTime!="" if fixTime else "00:00",
            priority=request.form["modal-priority"],
        )
        with app.app_context():
            db.session.add(new_todo)
            db.session.commit()
        return redirect(url_for('home'))
    

@app.route('/edit', methods=["POST"])
def edit():

   
    changed_text=request.form["modal-text"]
    taskId=request.form["modal-id"]

    
    taskDate=request.form["modal-date"]

    fixedTime= None
    taskTime=request.form["modal-time"]
    if (taskTime):
        taskTime=taskTime.split(":")
        print(taskTime)
        fixedTime=taskTime[0]+taskTime[1]
        




    
    task=Tasks.query.get(taskId)
    

    task.name=changed_text
    task.priority=request.form["modal-priority"]



    if taskDate is not None:
        task.endDate = taskDate

    if fixedTime is not None:
        task.endTime = fixedTime




    db.session.commit()
    return redirect(url_for('home'))
    



@app.route('/delete/<id>')
def delete(id):
    task_to_delete=Tasks.query.get(id)
    db.session.delete(task_to_delete)
    db.session.commit()
    return redirect(url_for('home'))

@app.route('/login', methods=["GET", "POST"])
def login():
    if request.method=="POST":
        name=request.form.get('name')
        password=request.form.get('password')


        try:
            user=User.query.filter_by(name=name).first()
            print(user)

            if check_password_hash(user.password, password):
                login_user(user)
                return redirect(url_for('home'))
            else:
                return render_template("login.html",login_error=True)
        except:
            return render_template("login.html",login_error=True)


        
    return render_template("login.html")

@app.route('/check/<id>', methods=["POST"])
async def check(id):
    
    task=Tasks.query.get(id)
    task.done=not(task.done)
    db.session.commit()
    
    return 'Task finished',204
        

@app.route('/register', methods=["GET","POST"])
def register():
    if request.method=="POST":
        
        new_user=User(
            name=request.form.get('name'),
            password=generate_password_hash(request.form.get('password'), method="pbkdf2:sha256", salt_length=8)
        )
        db.session.add(new_user)
        db.session.commit()
        login_user(new_user)
        return redirect(url_for('home'))
    return render_template('register.html')


@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('home'))



if __name__ == '__main__':
    app.run(debug=True)