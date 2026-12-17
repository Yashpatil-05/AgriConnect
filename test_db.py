from app import app
from models import Farmer

with app.app_context():

    # check if farmer alredy exists
    farmer = Farmer.query.filter_by(
        name="Sahajanand Swami",
    ).first()

    if farmer is None:
        new_farmer = Farmer(
            name="Sahajanand Swami",
            city="Akshardham"
        )

        #Insert record into database
        from extension import db

        db.session.add(new_farmer)
        db.session.commit()

        print("Farmer inserted successfully")

    else:
        print("Farmer already exists!")

    #retrieve farmer record
    farmers=Farmer.query.all()

    print("\n Farmer Records:")

    for f in farmers:
        print(f.frmer_id, f.name, f.city)

