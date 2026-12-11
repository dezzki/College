#multiple_linearregression
# Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

# Create dataset
data = {
    'Experience': [1, 3, 5, 7, 10, 12],
    'Age': [22, 25, 28, 32, 35, 40],
    'Education': [12, 14, 16, 16, 18, 18],
    'Salary': [25000, 35000, 50000, 65000, 85000, 100000]
}

df = pd.DataFrame(data)

# Input and output
X = df[['Experience', 'Age', 'Education']]
y = df['Salary']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Results
print("Coefficients:", model.coef_)
print("Intercept:", model.intercept_)
print("Predicted Salary:", y_pred)
print("Actual Salary:", list(y_test))

# Evaluation
print("R2 Score:", r2_score(y_test, y_pred))
print("MSE:", mean_squared_error(y_test, y_pred))
