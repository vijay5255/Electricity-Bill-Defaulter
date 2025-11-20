from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
import pandas as pd
import pickle

df = pd.read_csv('electricity_defaulters_large.csv')

le = LabelEncoder()
categorical_column = ['Customer_Type','Region']
for col in categorical_column:
    df[col] = le.fit_transform(df[col])

X=df[['Customer_Type','Units_Consumed','Avg_Monthly_Usage','Bill_Amount','Payment_Delay_Days','No_of_Past_Defaults','Region','Income']]
y=df['Defaulter']

model = DecisionTreeClassifier(random_state=45)

model.fit(X,y)

pred = model.predict(X)
print(pred)


model_file = open('model.pkl', 'wb')
pickle.dump(model, model_file)
model_file.close()


