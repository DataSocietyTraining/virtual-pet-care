# Create a Flask app using SQLAlchemy and Flask-Migrate with SQLite. db and Pet are already defined in models.py. In app.py, import them, configure the app, call db.init_app(app), and create tables using db.create_all() inside app.app_context(). Add routes: '/' to list pets (index.html) and '/add_pet' for GET/POST to add a pet (name, breed, age) and redirect. Skip validation.
from flask import Flask, render_template, request, redirect, url_for
from flask_migrate import Migrate
from models import db, Pet

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pets.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
migrate = Migrate(app, db)

# Create tables
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    pets = Pet.query.all()
    return render_template('index.html', pets=pets)


@app.route('/add_pet', methods=['GET', 'POST'])
def add_pet():
    if request.method == 'POST':
       name = request.form['name']
       breed = request.form['breed']
       age = request.form['age']
       new_pet = Pet(name=name, breed=breed, age=age)
       db.session.add(new_pet)
       db.session.commit()
       return redirect(url_for('index'))
    return render_template('add_pet.html')

    

if __name__ == '__main__':
    app.run(debug=True)







