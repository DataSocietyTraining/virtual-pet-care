# SQL Alchemy ORM model with atrribu name,breed,age,feeding,grooming and vet_visit.
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Pet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    breed = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    
    
    def __init__(self, name, breed, age, last_fed=None, last_groomed=None, last_vet_visit=None):
        self.name = name
        self.breed = breed
        self.age = age
        
        
    def __repr__(self):
        return f'<Pet {self.name}>'


