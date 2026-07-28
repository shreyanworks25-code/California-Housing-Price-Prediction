import pickle
import pandas as pd

# Load the saved model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

print("=== California House Price Prediction ===")

# Take input from the user
MedInc = float(input("Enter Median Income: "))
HouseAge = float(input("Enter House Age: "))
AveRooms = float(input("Enter Average Rooms: "))
AveBedrms = float(input("Enter Average Bedrooms: "))
Population = float(input("Enter Population: "))
AveOccup = float(input("Enter Average Occupancy: "))
Latitude = float(input("Enter Latitude: "))
Longitude = float(input("Enter Longitude: "))

# Create a DataFrame
new_data = pd.DataFrame({
    "MedInc": [MedInc],
    "HouseAge": [HouseAge],
    "AveRooms": [AveRooms],
    "AveBedrms": [AveBedrms],
    "Population": [Population],
    "AveOccup": [AveOccup],
    "Latitude": [Latitude],
    "Longitude": [Longitude]
})

# Predict
prediction = model.predict(new_data)

print("\nPredicted House Value:", prediction[0])