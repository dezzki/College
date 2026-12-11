#polynomial regression with train test split

# Step 1: Import required libraries
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error, r2_score

# Step 2: Create dataset
np.random.seed(42)
X = np.linspace(-3, 3, 150).reshape(-1, 1)
y = 2 + 1.5 * X[:, 0] + 2 * X[:, 0] ** 2 + np.random.normal(0, 2, 150)

# Step 3: Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 4: Create Polynomial Regression model
model = make_pipeline(
    PolynomialFeatures(degree=2, include_bias=False),
    LinearRegression()
)

# Step 5: Train the model
model.fit(X_train, y_train)

# Step 6: Make predictions
y_pred = model.predict(X_test)

# Step 7: Evaluate the model
print("Mean Squared Error:", mean_squared_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))

# Step 8: Visualize results
X_plot = np.linspace(X.min(), X.max(), 300).reshape(-1, 1)
y_plot = model.predict(X_plot)

plt.scatter(X_test, y_test, color="blue", label="Actual test values")
plt.plot(X_plot, y_plot, color="red", label="Polynomial regression")
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Polynomial Regression")
plt.legend()
plt.show()
