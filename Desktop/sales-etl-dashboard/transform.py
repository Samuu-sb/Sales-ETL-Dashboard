import pandas as pd

def transform_data(df):

    # Eliminar duplicados
    df = df.drop_duplicates()

    # Convertir fecha
    df["fecha"] = pd.to_datetime(df["fecha"])

    # Crear columna calculada
    df["venta_total"] = (
        df["cantidad"] *
        df["precio_unitario"]
    )

    return df