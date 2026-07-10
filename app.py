from flask import Flask,request,jsonify,render_template,redirect,url_for
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt

app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///users.db'
db=SQLAlchemy(app)
bcrypt=Bcrypt(app)

class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(80),unique=True)
    email=db.Column(db.String(120),unique=True)
    password=db.Column(db.String(255))

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return redirect('/login')

@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        u=request.form['username']
        e=request.form['email']
        p=bcrypt.generate_password_hash(request.form['password']).decode()
        db.session.add(User(username=u,email=e,password=p))
        db.session.commit()
        return redirect('/login')
    return render_template('register.html')

@app.route('/login',methods=['GET','POST'])
def login():
    msg=''
    if request.method=='POST':
        e=request.form['email']
        p=request.form['password']
        user=User.query.filter_by(email=e).first()
        if user and bcrypt.check_password_hash(user.password,p):
            return render_template('dashboard.html',user=user.username)
        msg='Invalid credentials'
    return render_template('login.html',msg=msg)

if __name__=='__main__':
    app.run(debug=True)
