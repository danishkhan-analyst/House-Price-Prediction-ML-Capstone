"""
Data Preprocessing Module
"""

from sklearn.preprocessing import LabelEncoder, StandardScaler


def preprocess(df):

    encoder = LabelEncoder()

    df["Location"] = encoder.fit_transform(df["Location"])
    df["Property_Type"] = encoder.fit_transform(df["Property_Type"])

    X = df.drop(["Property_ID", "Price"], axis=1)
    y = df["Price"]

    scaler = StandardScaler()

    X = scaler.fit_transform(X)

    return X, y