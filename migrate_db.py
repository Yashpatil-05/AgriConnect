from app import app 
from extension import db
from sqlalchemy import text

with app.app_context():
    with db.engine.connect() as connection:
        connection.execute(
            text("ALTER TABLE farmers ADD COLUMN password VARCHAR(255)")

        )
        connection.commit()

        print("Password column added successfully !")
        