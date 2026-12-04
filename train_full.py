import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor

model = RandomForestRegressor(n_jobs=-1, random_state=42, n_estimators=2000, max_depth=8, min_samples_split=6, min_samples_leaf=10)
data = pd.read_csv("data.csv", index_col=False)
data["smoker"] = data["smoker"].map({"no": 0, "yes": 1})
data["region"] = data["region"].map({"southwest": 0, "southeast": 1, "northwest": 2, "northeast": 3})
data["sex"] = data["sex"].map({"male": 0, "female": 1})
x, y = data.drop(columns=["charges"]), data["charges"]
model.fit(x, y)
joblib.dump(model, "predictor.pkl")
print("Model saved successfully.")