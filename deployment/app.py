import joblib

model = joblib.load("deployment/house_price_model.pkl")

print("House Price Prediction")

area = float(input("Area: "))
bedrooms = int(input("Bedrooms: "))
bathrooms = int(input("Bathrooms: "))
age = int(input("Age: "))
location = int(input("Location (0-2): "))
property_type = int(input("Property Type (0-2): "))

prediction = model.predict([[area, bedrooms, bathrooms, age, location, property_type]])

print("\nPredicted House Price:", int(prediction[0]))