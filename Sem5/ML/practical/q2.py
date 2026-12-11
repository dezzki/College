#simple linear regression with train test split

# Step 1: Import required libraries
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Step 2: Create dataset
X, y = make_regression(n_samples=200, n_features=1, noise=15, random_state=42)

# Step 3: Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 4: Create and train the Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Step 5: Make predictions
y_pred = model.predict(X_test)

# Step 6: Evaluate the model
print("Coefficient:", model.coef_[0])
print("Intercept:", model.intercept_)
print("Mean Squared Error:", mean_squared_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))

# Step 7: Visualize actual and predicted values
plt.scatter(X_test, y_test, color="blue", label="Actual values")
plt.scatter(X_test, y_pred, color="red", label="Predicted values")
order = np.argsort(X_test[:, 0])
plt.plot(X_test[order], y_pred[order], color="green", label="Regression line")
plt.xlabel("Feature")
plt.ylabel("Target")
plt.title("Simple Linear Regression")
plt.legend()
plt.show()
