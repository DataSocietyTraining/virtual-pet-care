# SQL Alchemy ORM model with atrribu name,breed,age,feeding,grooming and vet_visit.
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Pet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    breed = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    last_fed = db.Column(db.String(200),default="")
    last_groomed = db.Column(db.String(200),default="")
    last_vet_visit = db.Column(db.String(200),default="")
    
    def __init__(self, name, breed, age, last_fed=None, last_groomed=None, last_vet_visit=None):
        self.name = name
        self.breed = breed
        self.age = age
        self.last_fed = last_fed
        self.last_groomed = last_groomed
        self.last_vet_visit = last_vet_visit
        
    def __repr__(self):
        return f'<Pet {self.name}>'


