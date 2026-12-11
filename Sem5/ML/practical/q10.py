#svm
# Step 1: Import required libraries
from sklearn import datasets
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

# Step 2: Load the Iris dataset
iris = datasets.load_iris()

X = iris.data
y = iris.target

# Step 3: Split data into training and testing sets (70/30)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Step 4: Define the parameter grid
param_grid = {
    'C': [0.1, 1, 10, 50, 70, 100],
    'gamma': [1, 0.1, 0.01, 0.001],
    'kernel': ['rbf', 'linear', 'poly', 'sigmoid']
}

# Step 5: Initialize GridSearchCV
grid = GridSearchCV(
    SVC(),
    param_grid,
    refit=True,
    verbose=1,
    cv=5
)

# Step 6: Fit the grid search to training data
grid.fit(X_train, y_train)

# Step 7: Print best parameters
print("Best Parameters:", grid.best_params_)

# Step 8: Make predictions using the best model
y_pred = grid.predict(X_test)

# Step 9: Calculate accuracy
print(
    f"Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%"
)
