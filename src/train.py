import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score

df=pd.read_csv("data/housing.csv")



numerical_columns = df.select_dtypes(include=["float64","int64"]).columns
df[numerical_columns] = df[numerical_columns].fillna(df[numerical_columns].median())

categorical_columns = df.select_dtypes(include=["object"]).columns
df[categorical_columns]=df[categorical_columns].fillna("Missing")

df = pd.get_dummies(df,drop_first=True)

x=df.drop("SalePrice",axis=1)
y=df["SalePrice"]

X_train,X_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)

model = LinearRegression()
model.fit(X_train,y_train)
predict = model.predict(X_test)
print("Actual:",y_test)
print("predicted:",predict)
r2 = r2_score(y_test,predict)

print("R2 Score :",r2)
print("MSE:",mean_squared_error(y_test,predict))
print("MAE:",mean_absolute_error(y_test,predict))
# print(X_train.shape)
# print(X_test.shape)
# print(y_train.shape)
# print(y_test.shape)





