import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error, mean_absolute_percentage_error
from sklearn.ensemble import RandomForestRegressor
model = RandomForestRegressor(
    n_jobs=-1,
    random_state=42,
    n_estimators=2000,
    max_depth=8,
    min_samples_split=6,
    min_samples_leaf=10,
)
data = pd.read_csv("data.csv",index_col=False)
data['smoker'] = data['smoker'].map({"no":0,"yes":1})
data['region'] = data['region'].map({"southwest":0,"southeast":1,"northwest":2,"northeast":3})
data['sex'] = data['sex'].map({"male":0,'female':1})
x,y = data, data['charges']
x = x.drop(columns=['charges'])
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)
model.fit(x_train,y_train)
pred = model.predict(x_test)
r2 = r2_score(y_test,pred)
mse = mean_squared_error(y_test,pred)
mae = mean_absolute_error(y_test,pred)
mape = mean_absolute_percentage_error(y_test,pred)
print("R2 Score:",r2)
print("Mean Squared Error:",mse)
print("Mean Absolute Error:",mae)
print("Mean Absolute Percentage Error:",mape)
