from flask import Flask
from app.database import db
from app.models import Product
from app.config import DevelopmentConfig

def create_app():
    app = Flask(__name__)
    app.config.from_object(DevelopmentConfig)
    
    db.init_app(app)

    with app.app_context():
        db.create_all()
        seed_products()

    from app.routes import main
    app.register_blueprint(main)

    return app

def seed_products():
    if Product.query.first():
        return
    
    products = [
        Product(name="Luxury Face Cream", price=89.99, description="Anti-aging face cream", stock=25),
        Product(name="Foundation SPF30", price=65.00, description="Full coverage foundation", stock=40),
        Product(name="Argan Oil Shampoo", price=35.00, description="Moisturizing argan shampoo", stock=60),
        Product(name="Keratin Conditioner", price=32.00, description="Smoothing conditioner", stock=55),
        Product(name="Vitamin C Serum", price=120.00, description="Brightening face serum", stock=20),
        Product(name="Rose Water Toner", price=28.00, description="Natural facial toner", stock=45),
        Product(name="Body Butter Cream", price=45.00, description="Rich body moisturizer", stock=35),
        Product(name="Micellar Water", price=22.00, description="Gentle makeup remover", stock=50),
        Product(name="Lip Plumper Gloss", price=18.00, description="Volumizing lip gloss", stock=70),
        Product(name="Sunscreen SPF50", price=55.00, description="Daily sunscreen SPF50", stock=30),
    ]
    
    db.session.add_all(products)
    db.session.commit()
