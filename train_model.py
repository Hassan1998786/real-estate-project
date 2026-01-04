import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
import joblib

conn = sqlite3.connect("real_estate.db")
df = pd.read_sql_query("SELECT * FROM properties", conn)
conn.close()

X = df[['area', 'bedrooms', 'bathrooms', 'age', 'city']]
y = df['price']

preprocessor = ColumnTransformer(
    transformers=[
        ('city_encoder', OneHotEncoder(handle_unknown="ignore"), ['city'])
    ],
    remainder='passthrough'
)

X_processed = preprocessor.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_processed, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

joblib.dump(model, "house_price_model.pkl")
joblib.dump(preprocessor, "preprocessor.pkl")
