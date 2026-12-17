from extension import db

class Farmer(db.Model):
    __tablename__ = "farmers"

    frmer_id = db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(100), nullable=False)
    city=db.Column(db.String(100), nullable=False)
    password=db.Column(db.String(255),nullable=True)

class Product(db.Model):
    __tablename__="products"

    prduct_id=db.Column(db.Integer, primary_key=True)
    crop_name=db.Column(db.String(100), nullable=False)
    price=db.Column(db.Float, nullable=False)
    stock=db.Column(db.Integer, nullable=False)

    frmer_id=db.Column(
        db.Integer,
        db.ForeignKey("farmers.frmer_id"),
        nullable=False
    )

    farmer=db.relationship("Farmer", backref="products")
