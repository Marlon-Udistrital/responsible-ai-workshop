import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv('data/credit_data.csv')
X = df.drop('approved', axis=1)
y = df['approved']

preprocessor = ColumnTransformer([
    ('cat', OneHotEncoder(drop='first'), ['gender']),
    ('num', 'passthrough', ['income', 'age', 'credit_score'])
])

model = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(random_state=42))
])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model.fit(X_train, y_train)
preds = model.predict(X_test)

print('Accuracy:', round(accuracy_score(y_test, preds), 4))
results = X_test.copy()
results['prediction'] = preds
print('\nTasa de aprobación por género:')
print(results.groupby('gender')['prediction'].mean())
