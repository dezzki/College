#knn
# Step 1: Import required libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# Step 2: Load Iris dataset
iris = load_iris()

X = iris.data
y = iris.target

# Step 3: Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 4: Apply feature scaling
scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Step 5: Create KNN classifier
knn = KNeighborsClassifier(n_neighbors=5)

# Step 6: Train the model
knn.fit(X_train, y_train)

# Step 7: Make predictions
y_pred = knn.predict(X_test)

# Step 8: Calculate accuracy
print("Accuracy:", accuracy_score(y_test, y_pred) * 100, "%")

# Step 9: Calculate precision
print("Precision:", precision_score(
    y_test, y_pred, average='weighted'
))

# Step 10: Calculate recall
print("Recall:", recall_score(
    y_test, y_pred, average='weighted'
))

# Step 11: Calculate F1 Score
print("F1 Score:", f1_score(
    y_test, y_pred, average='weighted'
))

# Step 12: Display confusion matrix
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Step 13: Display classification report
print("\nClassification Report:")
print(classification_report(
    y_test, y_pred, target_names=iris.target_names
))
