from sqlalchemy import create_engine

PASSWORD = "sabola02"

def load_data(df):

    engine = create_engine(
        f"postgresql://postgres:{PASSWORD}@localhost:5432/ventas_db"
    )

    df.to_sql(
        "ventas",
        engine,
        if_exists="replace",
        index=False
    )

    print("Datos cargados en PostgreSQL")