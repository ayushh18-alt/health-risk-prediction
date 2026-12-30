"""Generate entirely fictional rows for a classroom ML demonstration."""
import numpy as np
import pandas as pd

def make_demo_data(n=600, seed=42):
    rng = np.random.default_rng(seed)
    x = rng.normal(size=n)
    noise = rng.normal(size=n)
    age = np.clip(np.rint(45 + 12*x + 6*noise),18,80).astype(int)
    height = rng.uniform(150,190,n)
    weight = np.clip(72+12*x+rng.normal(0,8,n),40,130)
    data = pd.DataFrame({
        "Patient_ID": np.arange(1,n+1), "Age": age,
        "Gender": rng.integers(0,2,n), "Height": height, "Weight": weight,
        "BMI": weight/(height/100)**2,
        "Blood_Pressure_Systolic": 120+10*x+rng.normal(0,8,n),
        "Blood_Pressure_Diastolic": 75+5*x+rng.normal(0,5,n),
        "Heart_Rate": 72+4*x+rng.normal(0,7,n),
        "Cholesterol": 190+15*x+rng.normal(0,20,n),
        "Blood_Sugar": 100+10*x+rng.normal(0,12,n),
        "Sleep_Hours": np.clip(7-.4*x+rng.normal(0,1,n),4,11),
        "Water_Intake": rng.uniform(1,3,n),
        "Exercise_Hours": rng.uniform(0,8,n),
        "Smoking": rng.integers(0,2,n), "Alcohol_Consumption": rng.integers(0,4,n),
        "Family_History": rng.integers(0,2,n),
        "Stress_Level": rng.integers(1,6,n),
        "Fruit_Vegetable_Intake": rng.integers(1,6,n),
        "Fast_Food_Weekly": rng.integers(0,8,n),
    })
    # Arbitrary synthetic classes, not thresholds for medical risk.
    latent = x + .65*rng.normal(size=n)
    data["Risk"] = np.where(latent < -.45,"Low",np.where(latent > .45,"High","Medium"))
    return data
