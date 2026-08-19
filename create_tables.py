from db import engine, Base
from models import User, Route, Platform, FarePrediction

Base.metadata.create_all(bind=engine)

print("Tables created successfully!")