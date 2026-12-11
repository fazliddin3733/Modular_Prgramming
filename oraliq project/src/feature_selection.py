import pandas as pd
df=pd.read_csv("../Data/engineered/engineered.csv")
from sklearn.model_selection import train_test_split
x = df.drop("price", axis=1)
y = df["price"]
x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.2,random_state=42)

def feature_selection(x_train, x_test):
    drop_cols = [
        "phone",
        "is_demo",
        "managed",
        "stock_display",
        "price_difference",
        "discount_percent",
        "stock_value",
        "price_category"
    ]
    x_train = x_train.drop(columns=drop_cols, errors="ignore")
    x_test = x_test.drop(columns=drop_cols, errors="ignore")

    return x_train, x_test
