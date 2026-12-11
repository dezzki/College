#logistic regression
# Step 1: Import required libraries
from sklearn.model_selection import train_test_split
from sklearn import datasets, linear_model, metrics
from sklearn.linear_model import SGDClassifier

# Step 2: Load Diabetes Dataset
diabetes = datasets.load_diabetes()

X = diabetes.data
y = diabetes.target

# Step 3: Convert regression target into classification labels
threshold = y.mean()

y = (y > threshold).astype(int)

# Step 4: Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1
)

# Step 5: Apply Logistic Regression
reg = linear_model.LogisticRegression(
    max_iter=1000,
    random_state=10,
    solver='liblinear'
)

# Train Logistic Regression model
reg.fit(X_train, y_train)

# Predict using Logistic Regression
y_pred = reg.predict(X_test)

# Step 6: Apply SGD Classifier
clf = SGDClassifier(
    loss="log_loss",
    penalty="l1",
    max_iter=30,
    random_state=10
)

# Train SGD model
clf.fit(X_train, y_train)

# Predict using SGD Classifier
y_pred1 = clf.predict(X_test)

# Step 7: Calculate and display accuracy
print(
    f"Logistic Regression model accuracy: "
    f"{metrics.accuracy_score(y_test, y_pred) * 100:.2f}%"
)

print(
    f"SGD model accuracy: "
    f"{metrics.accuracy_score(y_test, y_pred1) * 100:.2f}%"
)
