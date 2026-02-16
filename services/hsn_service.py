import pandas as pd

DATA_PATH = "data/hsn_products.csv"

def get_hsn_from_product(product_name):
    df = pd.read_csv(DATA_PATH)

    product_name = product_name.lower()

    for _, row in df.iterrows():
        if row["product_name"].lower() in product_name:
            return str(row["hsn_code"])

    return None
