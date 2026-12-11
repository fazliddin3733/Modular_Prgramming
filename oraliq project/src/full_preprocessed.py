from sklearn.preprocessing import LabelEncoder, MinMaxScaler

def preprocessing(x_train, x_test):
    x_train = x_train.copy()
    x_test = x_test.copy()

    cat_cols = x_train.select_dtypes(
        include=["object", "str", "category"]
    ).columns

    bool_cols = x_train.select_dtypes(
        include="bool"
    ).columns

    num_cols = x_train.select_dtypes(
        include="number"
    ).columns

    for col in cat_cols:
        le = LabelEncoder()
        x_train[col] = le.fit_transform(x_train[col].astype(str))

        mapping = dict(zip(le.classes_, le.transform(le.classes_)))
        x_test[col] = (
            x_test[col].astype(str).map(mapping).fillna(-1).astype(int)
        )

    for col in bool_cols:
        x_train[col] = x_train[col].astype(int)
        x_test[col] = x_test[col].astype(int)

    scaler = MinMaxScaler()

    scale_cols = list(cat_cols) + list(bool_cols) + list(num_cols)

    x_train[scale_cols] = scaler.fit_transform(x_train[scale_cols])
    x_test[scale_cols] = scaler.transform(x_test[scale_cols])

    return x_train, x_test