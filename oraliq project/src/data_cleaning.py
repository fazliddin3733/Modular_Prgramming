def fillmiss(bigdataset):
    for col in bigdataset.columns:

        if bigdataset[col].dtype in ["object", "string"]:
            if bigdataset[col].isnull().sum() > 0:
                bigdataset[col] = bigdataset[col].fillna(bigdataset[col].mode()[0])

        elif bigdataset[col].dtype == "bool":
            if bigdataset[col].isnull().sum() > 0:
                bigdataset[col] = bigdataset[col].fillna(bigdataset[col].mode()[0])

        elif pd.api.types.is_numeric_dtype(bigdataset[col]):
            if bigdataset[col].isnull().sum() > 0:
                bigdataset[col] = bigdataset[col].fillna(bigdataset[col].median())

    return bigdataset