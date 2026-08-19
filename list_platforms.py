from db import SessionLocal
from models import Platform

db = SessionLocal()
platforms = db.query(Platform).all()
print('Platforms count:', len(platforms))
for p in platforms:
    print(p.platform_id, p.platform_name, float(p.base_fare), float(p.per_km_rate) if p.per_km_rate is not None else None)

db.close()
