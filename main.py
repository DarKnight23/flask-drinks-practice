from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
db = SQLAlchemy(app)


class Drink(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    description = db.Column(db.String(120))

    def __repr__(self):
        return f"{self.name} - {self.description}"


@app.route('/')
def index():
    return 'Hello!'


@app.route('/drinks')
def get_drinks():
    drinks = Drink.query.all()
    return {"drinks": [{"name": d.name, "description": d.description} for d in drinks]}

@app.route('/drinks/<int:id>')
def get_drink(id):
    drink = db.get_or_404(Drink, id)
    return {"name": drink.name, "description": drink.description}

@app.route('/drinks', methods = ['POST'])
def add_drink():
    data = request.get_json()
    if not data or 'name' not in data:
        return {"error": "name is required"}, 400
    
    drink = Drink(name=data['name'], description = data.get('description'))
    db.session.add(drink)
    db.session.commit()
    return{"id": drink.id}, 201

@app.route('/drinks/<id>', methods = ['DELETE'])
def delete_drink(id):
    drink = Drink.query.get(id)
    if drink is None:
        return{"error": "not found"}
    db.session.delete(drink)
    db.session.commit()
    return{"message": "doneee"}


if __name__ == '__main__':
    app.run(debug=True)