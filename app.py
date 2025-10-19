
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from models.user import User

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgres://earntowatch_db_user:OzAmzJTZyiwxlZHN6MKiJvUap87vSqtk@dpg-d3qcejk9c44c73cl9nu0-a/earntowatch_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

@app.route("/test-db")
def test_db():
    try:
        with app.app_context():
            db.create_all()
            test_user = User(username='testuser')
            db.session.add(test_user)
            db.session.commit()
            return "Database connection successful and test user added!"
    except Exception as e:
        return f"Database connection failed: {str(e)}"

if __name__ == "__main__":
    app.run(debug=True)
