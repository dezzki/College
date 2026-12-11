#decision tree classification

# Step 1: Import required libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Step 2: Load Iris dataset
iris = load_iris()

X = iris.data
y = iris.target

# Step 3: Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=95
)

# Step 4: Import GridSearchCV
# Define hyperparameter grid
param_grid = {
    'criterion': ['gini', 'entropy', 'log_loss'],
    'splitter': ['best', 'random'],
    'max_depth': [None, 10, 20, 30, 40, 50],
    'min_samples_split': [2, 5, 10],
    'min_samples_leaf': [1, 2, 4],
    'max_features': [None, 'sqrt', 'log2'],
    'max_leaf_nodes': [None, 10, 20, 30, 40, 50],
    'min_impurity_decrease': [0.0, 0.01, 0.1],
    'ccp_alpha': [0.0, 0.001, 0.01]
}

# Step 5: Initialize Decision Tree Classifier
clf = DecisionTreeClassifier(random_state=42)

# Step 6: Apply GridSearchCV
grid_search = GridSearchCV(
    estimator=clf,
    param_grid=param_grid,
    cv=5,
    scoring='accuracy',
    n_jobs=-1,
    verbose=1
)

# Step 7: Train GridSearchCV
grid_search.fit(X_train, y_train)

# Step 8: Print best parameters
print("Best Parameters:")
print(grid_search.best_params_)

# Step 9: Initialize classifier with best parameters
clf = DecisionTreeClassifier(
    **grid_search.best_params_,
    random_state=42
)

# Step 10: Train the classifier
clf.fit(X_train, y_train)

# Step 11: Predict using classifier
y_pred = clf.predict(X_test)

# Step 12: Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy)

# Step 13: Visualize Decision Tree
plt.figure(figsize=(12, 10))

plot_tree(
    clf,
    feature_names=iris.feature_names,
    class_names=iris.target_names,
    filled=True,
    rounded=True
)

plt.show()
