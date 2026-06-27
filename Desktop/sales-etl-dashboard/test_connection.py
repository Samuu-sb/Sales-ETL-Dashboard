from sqlalchemy import create_engine

PASSWORD = "sabola02"

engine = create_engine(
    f"postgresql://postgres:{PASSWORD}@localhost:5432/ventas_db"
)

with engine.connect() as conn:
    print("✅ Conexión exitosa a PostgreSQL")