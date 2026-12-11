#lasso
# Import libraries
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Lasso
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import r2_score, mean_squared_error

# Load dataset
diabetes = load_diabetes()

X = diabetes.data
y = diabetes.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create Lasso Regression model
model = make_pipeline(
    StandardScaler(),
    Lasso(alpha=0.1, max_iter=10000)
)

# Train model
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Evaluation
print("Predicted Values:", y_pred[:10])
print("Actual Values:", y_test[:10])

print("R2 Score:", r2_score(y_test, y_pred))
print("Mean Squared Error:",
      mean_squared_error(y_test, y_pred))

# Display coefficients
lasso_model = model.named_steps['lasso']
print("Lasso Coefficients:", lasso_model.coef_)

# ---- Ridge Regression ----

#ridge_regression
# Import libraries
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import r2_score, mean_squared_error

# Load dataset
diabetes = load_diabetes()

X = diabetes.data
y = diabetes.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create Ridge Regression model
model = make_pipeline(
    StandardScaler(),
    Ridge(alpha=1.0)
)

# Train model
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Evaluation
print("Predicted Values:", y_pred[:10])
print("Actual Values:", y_test[:10])

print("R2 Score:", r2_score(y_test, y_pred))
print("Mean Squared Error:",
      mean_squared_error(y_test, y_pred))
