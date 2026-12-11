```python
#naivebayes
import pandas as pd
from sklearn.naive_bayes import GaussianNB
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

#Load Titanic dataset
try:
    df = pd.read_csv("titanic.csv")
except:
    import seaborn as sns
    df = sns.load_dataset("titanic")

#select relevant features
features = ['pclass', 'sex', 'age', 'sibsp', 'parch', 'fare', 'embarked']
df = df[features+ ['survived']].copy()

#handle missing values
df['age']= df['age'].fillna(df['age'].median())
df['fare']= df['fare'].fillna(df['fare'].median())
df['embarked']= df['embarked'].fillna(df['embarked'].mode()[0])

#convert categorical values into numbers
sex_encoder = LabelEncoder()
embarked_encoder = LabelEncoder()

df['sex']= sex_encoder.fit_transform(df['sex'])
df['embarked']= embarked_encoder.fit_transform(df['embarked'])

#separate features (x) and target (y)
x= df.drop('survived', axis=1)
y= df['survived']

#split into training and testing data
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

#create naive bayes classifier
nb_classifier = GaussianNB()

#train the model
nb_classifier.fit(x_train, y_train)

#Make predictions
y_pred = nb_classifier.predict(x_test)

#evaluate the model
print("accuracy:", accuracy_score(y_test, y_pred))
print("\nconfusion matrix:")
print(confusion_matrix(y_test, y_pred))
print("\nclassification report:")
print(classification_report(y_test, y_pred))

#example prediction
example_passenger=pd.DataFrame({
    'pclass':[3],
    'sex':[sex_encoder.transform(['male'])[0]],
    'age':[25],
    'sibsp':[0],
    'parch':[0],
    'fare':[7.25],
    'embarked':[embarked_encoder.transform(['S'])[0]]
})

prediction= nb_classifier.predict(example_passenger)

print("\nexample prediction:",
    "survived" if prediction[0]==1 else
"did not survive")
```

```text
accuracy: 0.776536312849162

confusion matrix:
[[82 23]
 [17 57]]

classification report:
              precision    recall  f1-score   support

           0       0.83      0.78      0.80       105
           1       0.71      0.77      0.74        74

    accuracy                           0.78       179
   macro avg       0.77      0.78      0.77       179
weighted avg       0.78      0.78      0.78       179


example prediction: did not survive
```

```python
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
```

```text
Coefficient: 86.8179832808543
Intercept: 1.8345766385094247
Mean Squared Error: 246.12179288664484
R2 Score: 0.968085389031325
```

```python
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
```

```text
Coefficients: [ 7.50000000e+03 -1.30739863e-12 -1.25000000e+03]
Intercept: 32500.000000000044
Predicted Salary: [25000. 37500.]
Actual Salary: [25000, 35000]
R2 Score: 0.8750000000000014
MSE: 3124999.9999999637
```

```python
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
```

```text
Mean Squared Error: 3.4617156201320336
R2 Score: 0.9177171642505597
```

```python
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
```

```text
Predicted Values: [140.22873021 180.32348786 137.01495542 291.37183954 122.81488732
  92.63095101 257.89048774 184.44969802  88.02758275 109.99180056]
Actual Values: [219.  70. 202. 230. 111.  84. 242. 272.  94.  96.]
R2 Score: 0.45554139902790414
Mean Squared Error: 2884.6242887352123
Lasso Coefficients: [  1.73045056 -11.31635911  25.82462699  16.64425156 -29.35841191
  13.27584411   0.5479479   10.23616805  29.63282611   2.39347521]
```

```python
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
```

```text
Predicted Values: [139.86277405 179.9582406  135.71687469 292.11578228 123.18931464
  92.63420961 257.85540931 182.98437571  88.57110276 109.34130188]
Actual Values: [219.  70. 202. 230. 111.  84. 242. 272.  94.  96.]
R2 Score: 0.45414652070698225
Mean Squared Error: 2892.0145657501726
```

```python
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
```

```text
Logistic Regression model accuracy: 76.40%
SGD model accuracy: 73.03%
```

```python
#neural_networks
# Step 1: Import libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report

# Step 2: Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Step 3: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 4: Feature scaling
scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Step 5: Create Neural Network
model = MLPClassifier(
    hidden_layer_sizes=(10, 5),
    activation='relu',
    solver='adam',
    learning_rate_init=0.001,
    max_iter=1000,
    random_state=42
)

# Step 6: Train the model
model.fit(X_train, y_train)

# Step 7: Predict output
y_pred = model.predict(X_test)

# Step 8: Evaluate model
print("Actual Values:", y_test)
print("Predicted Values:", y_pred)

print("\nAccuracy:",
    accuracy_score(y_test, y_pred) * 100, "%")

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(
    y_test, y_pred, target_names=iris.target_names
))
```

```text
Actual Values: [1 0 2 1 1 0 1 2 1 1 2 0 0 0 0 1 2 1 1 2 0 2 0 2 2 2 2 2 0 0]
Predicted Values: [1 0 2 1 1 0 1 2 1 1 2 0 0 0 0 1 2 1 1 2 0 2 0 2 2 2 2 2 0 0]

Accuracy: 100.0 %

Confusion Matrix:
[[10  0  0]
 [ 0  9  0]
 [ 0  0 11]]

Classification Report:
              precision    recall  f1-score   support

      setosa       1.00      1.00      1.00        10
  versicolor       1.00      1.00      1.00         9
   virginica       1.00      1.00      1.00        11

    accuracy                           1.00        30
   macro avg       1.00      1.00      1.00        30
weighted avg       1.00      1.00      1.00        30
```

```python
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
```

```text
Accuracy: 100.0 %
Precision: 1.0
Recall: 1.0
F1 Score: 1.0
Confusion Matrix:
[[10  0  0]
 [ 0  9  0]
 [ 0  0 11]]

Classification Report:
              precision    recall  f1-score   support

      setosa       1.00      1.00      1.00        10
  versicolor       1.00      1.00      1.00         9
   virginica       1.00      1.00      1.00        11

    accuracy                           1.00        30
   macro avg       1.00      1.00      1.00        30
weighted avg       1.00      1.00      1.00        30
```

```python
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
```

```text
Fitting 5 folds for each of 52488 candidates, totalling 262440 fits
Best Parameters:
{'ccp_alpha': 0.0, 'criterion': 'entropy', 'max_depth': None, 'max_features': 'sqrt', 'max_leaf_nodes': None, 'min_impurity_decrease': 0.0, 'min_samples_leaf': 1, 'min_samples_split': 2, 'splitter
Accuracy: 0.9333333333333333
```

```python
#BCE_decisiontree
# Step 1: Import libraries
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report,
    log_loss
)

# Step 2: Load dataset
data = load_breast_cancer()

X = data.data
y = data.target

# Step 3: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Step 4: Create Decision Tree Classifier
model = DecisionTreeClassifier(
    criterion='log_loss',
    max_depth=5,
    random_state=42
)

# Step 5: Train the model
model.fit(X_train, y_train)

# Step 6: Predict classes
y_pred = model.predict(X_test)

# Step 7: Predict probabilities
y_prob = model.predict_proba(X_test)

# Step 8: Evaluate the model
print("Accuracy:",
    accuracy_score(y_test, y_pred))

print("\nBinary Cross-Entropy Loss:",
    log_loss(y_test, y_prob))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    target_names=data.target_names
))
```

```text
Accuracy: 0.9298245614035088

Binary Cross-Entropy Loss: 2.2419050009828307

Confusion Matrix:
[[40  2]
 [ 6 66]]

Classification Report:
              precision    recall  f1-score   support

   malignant       0.87      0.95      0.91        42
      benign       0.97      0.92      0.94        72

    accuracy                           0.93       114
   macro avg       0.92      0.93      0.93       114
weighted avg       0.93      0.93      0.93       114
```

```python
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
```

```text
Fitting 5 folds for each of 96 candidates, totalling 480 fits
Best Parameters: {'C': 100, 'gamma': 0.01, 'kernel': 'rbf'}
Accuracy: 100.00%
```

```python
#kmeans clustering
import numpy as np
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Step 1: Create dataset
X = np.array([[1, 2],[1.5, 1.8],[5, 8],[8, 8],[1, 0.6],[9, 11],[8, 2],[10, 2],[9, 3]])

# Step 2: Apply K-Means clustering
kmeans = KMeans(
    n_clusters=3,
    random_state=0,
    n_init='auto'
)

# Step 3: Train the model
kmeans.fit(X)

# Step 4: Get cluster labels
labels = kmeans.labels_

# Step 5: Get cluster centroids
centroids = kmeans.cluster_centers_

# Step 6: Print results
print("Cluster Labels for each data point:\n", labels)

print("Cluster Centroids:\n", centroids)

# Step 7: Plot the clusters
plt.scatter(
    X[:, 0], X[:, 1],
    c=labels,
    cmap='viridis',
    marker='o',
    label='Data Points'
)

# Plot centroids
plt.scatter(
    centroids[:, 0],
    centroids[:, 1],
    s=100,
    c='red',
    marker='x',
    label='Centroids'
)

plt.title('K-Means Clustering')
plt.xlabel('Feature 1')
plt.ylabel('Feature 2')
plt.legend()
plt.grid(True)
plt.show()
```

```text
Cluster Labels for each data point:
 [0 0 2 2 0 2 1 1 1]
Cluster Centroids:
 [[1.16666667 1.46666667]
 [9.         2.33333333]
 [7.33333333 9.        ]]
```

```python
#hierarchical_clustering
# Step 1: Import libraries
import matplotlib.pyplot as plt
import pandas as pd

from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import silhouette_score

from scipy.cluster.hierarchy import dendrogram, linkage

# Step 2: Load the Iris dataset
iris = load_iris()
X = iris.data

# Step 3: Create a DataFrame
df = pd.DataFrame(X, columns=iris.feature_names)
print("Original Dataset:")
print(df.head())

# Step 4: Standardize the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 5: Create a dendrogram
linked = linkage(X_scaled, method='ward')

plt.figure(figsize=(12, 6))
dendrogram(linked)
plt.title("Hierarchical Clustering Dendrogram")
plt.xlabel("Data Points")
plt.ylabel("Distance")
plt.show()

# Step 6: Apply Agglomerative Clustering
model = AgglomerativeClustering(
    n_clusters=3,
    metric='euclidean',
    linkage='ward'
)

labels = model.fit_predict(X_scaled)

# Step 7: Display cluster assignments
df['Cluster'] = labels

print("\nCluster Assignments:")
print(df[['Cluster']].head(10))

# Step 8: Calculate Silhouette Score
score = silhouette_score(X_scaled, labels)
print("\nSilhouette Score:", score)

# Step 9: Visualize the clusters
plt.figure(figsize=(8, 5))

plt.scatter(
    X_scaled[:, 0],
    X_scaled[:, 1],
    c=labels,
    cmap='viridis'
)

plt.title("Agglomerative Hierarchical Clustering")
plt.xlabel("Sepal Length (Scaled)")
plt.ylabel("Sepal Width (Scaled)")
plt.show()
```

```text
Original Dataset:
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2

Cluster Assignments:
   Cluster
0        1
1        1
2        1
3        1
4        1
5        1
6        1
7        1
8        1
9        1

Silhouette Score: 0.4466890410285909
```

```python
#MinMaxScaler
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
data = {
    "age":[25,45,35,50,22],
    "Income":[50000,120000,85000,150000,42000]
}
df = pd.DataFrame(data)
print("Original Data:")
print(df)
print("\n"+"="*30+"\n")

norm_scaler = MinMaxScaler()
df_normalized = pd.DataFrame(
    norm_scaler.fit_transform(df),
    columns = df.columns
)
print("Normalized Data (Range 0 to 1):")
print(df_normalized)
print("\n"+"="*30+"\n")
```

```text
Original Data:
   age  Income
0   25   50000
1   45  120000
2   35   85000
3   50  150000
4   22   42000

==============================

Normalized Data (Range 0 to 1):
        age    Income
0  0.107143  0.074074
1  0.821429  0.722222
2  0.464286  0.398148
3  1.000000  1.000000
4  0.000000  0.000000
```

```python
#StandardScaler
import pandas as pd
from sklearn.preprocessing import StandardScaler

data = {
    "age":[25,45,35,50,22],
    "Income":[50000,120000,85000,150000,42000]
}
df = pd.DataFrame(data)
print("Original Data:")
print(df)
print("\n"+"="*30+"\n")

scaler=StandardScaler()
df_standardized=pd.DataFrame(
    scaler.fit_transform(df),
    columns=df.columns
)
print("Z-score Normalized Data:")
print(df_standardized)
print("\n"+"="*30+"\n")

```

```text
Original Data:
   age  Income
0   25   50000
1   45  120000
2   35   85000
3   50  150000
4   22   42000

==============================

Z-score Normalized Data:
        age    Income
0 -0.954812 -0.959709
1  0.881365  0.745358
2 -0.036724 -0.107176
3  1.340409  1.476101
4 -1.230238 -1.154574

==============================
```

```python
#RobustScaler
import pandas as pd
from sklearn.preprocessing import RobustScaler

data = {
    "age":[22,25,30,35,40,45,50,100],
    "Income":[30000,40000,50000,75000,90000,100000,120000,1000000]
}
df = pd.DataFrame(data)
print("Original Data:")
print(df)
print("\n"+"="*30+"\n")

scaler=RobustScaler()
df_robust=pd.DataFrame(
    scaler.fit_transform(df),
    columns=df.columns
)
print("Robust Scaled Data:")
print(df_robust)
```

```text
Original Data:
   age   Income
0   22    30000
1   25    40000
2   30    50000
3   35    75000
4   40    90000
5   45   100000
6   50   120000
7  100  1000000

==============================

Robust Scaled Data:
        age     Income
0 -0.885714  -0.913043
1 -0.714286  -0.739130
2 -0.428571  -0.565217
3 -0.142857  -0.130435
4  0.142857   0.130435
5  0.428571   0.304348
6  0.714286   0.652174
7  3.571429  15.956522
```

```python
#max abs scaling
import pandas as pd

data = {
    "age":[25,45,35,50,22],
    "Income":[50000,120000,85000,150000,42000]
}
df = pd.DataFrame(data)
print("Original Data:")
print(df)

scaled_df = df/df.abs().max()
print("Max absolute scaled data:")
print(scaled_df)

```

```text
Original Data:
   age  Income
0   25   50000
1   45  120000
2   35   85000
3   50  150000
4   22   42000
Max absolute scaled data:
    age    Income
0  0.50  0.333333
1  0.90  0.800000
2  0.70  0.566667
3  1.00  1.000000
4  0.44  0.280000
```

```python
#log transformation
import pandas as pd
import numpy as np

data = {
    "age": [25, 45, 35, 50, 22],
    "Income": [50000, 120000, 85000, 150000, 42000]
}

df = pd.DataFrame(data)

# Apply log transformation
df_log = np.log(df)

print(df_log)
```

```text
        age     Income
0  3.218876  10.819778
1  3.806662  11.695247
2  3.555348  11.350407
3  3.912023  11.918391
4  3.091042  10.645425
```

```python
#feature selection

# Step 1: Import required libraries
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.feature_selection import SelectKBest, f_classif, RFE
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# Step 2: Load dataset
data = load_breast_cancer()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = data.target

# Step 3: Apply SelectKBest feature selection
selector = SelectKBest(score_func=f_classif, k=10)
X_selected = selector.fit_transform(X, y)

# Step 4: Display selected features
selected_features = X.columns[selector.get_support()]
print("Selected Features using SelectKBest:")
print(selected_features.tolist())
print("Reduced Dataset Shape:", X_selected.shape)

# Step 5: Display feature scores
feature_scores = pd.Series(selector.scores_, index=X.columns)
print("\\nTop 10 Features:")
print(feature_scores.sort_values(ascending=False).head(10))

# Step 6: Apply Recursive Feature Elimination (RFE)
rfe = RFE(
    estimator=LogisticRegression(max_iter=5000),
    n_features_to_select=10
)
rfe.fit(X, y)

# Step 7: Display RFE selected features
rfe_features = X.columns[rfe.support_]
print("\\nSelected Features using RFE:")
print(rfe_features.tolist())
```

```text
Selected Features using SelectKBest:
['mean radius', 'mean perimeter', 'mean area', 'mean concavity', 'mean concave points', 'worst radius', 'worst perimeter', 'worst area', 'worst concavity', 'worst concave points']
Reduced Dataset Shape: (569, 10)
\nTop 10 Features:
worst concave points    964.385393
worst perimeter         897.944219
mean concave points     861.676020
worst radius            860.781707
mean perimeter          697.235272
worst area              661.600206
mean radius             646.981021
mean area               573.060747
mean concavity          533.793126
worst concavity         436.691939
dtype: float64
\nSelected Features using RFE:
['mean radius', 'mean compactness', 'mean concavity', 'texture error', 'worst radius', 'worst smoothness', 'worst compactness', 'worst concavity', 'worst concave points', 'worst symme
```

```python
#principal component analysis (PCA)

# Step 1: Import required libraries
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# Step 2: Load Iris dataset
iris = load_iris()
X = iris.data
y = iris.target

# Step 3: Standardize the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 4: Apply PCA to reduce dimensions to 2
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# Step 5: Display explained variance
print("Original number of features:", X.shape[1])
print("Reduced number of features:", X_pca.shape[1])
print("Explained Variance Ratio:", pca.explained_variance_ratio_)
print("Total Variance Retained:", pca.explained_variance_ratio_.sum())

# Step 6: Visualize PCA result
for class_id, class_name in enumerate(iris.target_names):
    plt.scatter(
        X_pca[y == class_id, 0],
        X_pca[y == class_id, 1],
        label=class_name
    )

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("PCA on Iris Dataset")
plt.legend()
plt.show()
```

```text
Original number of features: 4
Reduced number of features: 2
Explained Variance Ratio: [0.72962445 0.22850762]
Total Variance Retained: 0.9581320720000166
```

```python
#gradient descent

# Step 1: Import required libraries
import numpy as np
import matplotlib.pyplot as plt

# Step 2: Create sample dataset
np.random.seed(42)
X = 2 * np.random.rand(100, 1)
y = 4 + 3 * X + np.random.randn(100, 1)

# Step 3: Add intercept column
X_b = np.c_[np.ones((len(X), 1)), X]

# Step 4: Initialize parameters
theta = np.zeros((2, 1))
learning_rate = 0.1
iterations = 1000
m = len(X)
cost_history = []

# Step 5: Perform Batch Gradient Descent
for iteration in range(iterations):
    predictions = X_b @ theta
    errors = predictions - y
    gradients = (2 / m) * X_b.T @ errors
    theta = theta - learning_rate * gradients
    cost = np.mean(errors ** 2)
    cost_history.append(cost)

# Step 6: Display final parameters
print("Intercept:", theta[0, 0])
print("Coefficient:", theta[1, 0])
print("Final Mean Squared Error:", cost_history[-1])

# Step 7: Plot regression line
plt.scatter(X, y, label="Actual Data")
X_line = np.linspace(X.min(), X.max(), 100).reshape(-1, 1)
X_line_b = np.c_[np.ones((len(X_line), 1)), X_line]
y_line = X_line_b @ theta
plt.plot(X_line, y_line, color="red", label="Gradient Descent Fit")
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Linear Regression using Gradient Descent")
plt.legend()
plt.show()

# Step 8: Plot cost reduction
plt.plot(cost_history)
plt.xlabel("Iteration")
plt.ylabel("Mean Squared Error")
plt.title("Gradient Descent Cost Reduction")
plt.show()
```

```text
Intercept: 4.215096157546739
Coefficient: 2.7701133864384917
Final Mean Squared Error: 0.806584563967053
```

```python
#overfitting and underfitting

# Step 1: Import required libraries
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Step 2: Load dataset
data = load_breast_cancer()
X = data.data
y = data.target

# Step 3: Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Step 4: Train Decision Tree models with different depths
depth_values = [1, 2, 3, 5, 10, 20, None]
results = []

for depth in depth_values:
    model = DecisionTreeClassifier(max_depth=depth, random_state=42)
    model.fit(X_train, y_train)

    train_pred = model.predict(X_train)
    test_pred = model.predict(X_test)

    train_accuracy = accuracy_score(y_train, train_pred)
    test_accuracy = accuracy_score(y_test, test_pred)

    results.append({
        "Maximum Depth": str(depth),
        "Training Accuracy": train_accuracy,
        "Testing Accuracy": test_accuracy
    })

# Step 5: Display accuracy results
results_df = pd.DataFrame(results)
print(results_df.to_string(index=False))

# Step 6: Plot training and testing accuracy
plt.plot(
    results_df["Maximum Depth"],
    results_df["Training Accuracy"],
    marker="o",
    label="Training Accuracy"
)
plt.plot(
    results_df["Maximum Depth"],
    results_df["Testing Accuracy"],
    marker="o",
    label="Testing Accuracy"
)
plt.xlabel("Maximum Tree Depth")
plt.ylabel("Accuracy")
plt.title("Overfitting and Underfitting in Decision Trees")
plt.legend()
plt.grid(True)
plt.show()
```

```text
Maximum Depth  Training Accuracy  Testing Accuracy
            1           0.923077          0.921053
            2           0.958242          0.894737
            3           0.975824          0.938596
            5           0.993407          0.921053
           10           1.000000          0.912281
           20           1.000000          0.912281
         None           1.000000          0.912281
```

```python
#k fold cross validation

# Step 1: Import required libraries
import numpy as np
import pandas as pd
from sklearn.datasets import load_diabetes, load_breast_cancer
from sklearn.model_selection import KFold, StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.neural_network import MLPClassifier

# Step 2: Load regression dataset
diabetes = load_diabetes()
X_reg = diabetes.data
y_reg = diabetes.target

# Step 3: Apply 5-Fold Cross Validation for Regression
kf = KFold(n_splits=5, shuffle=True, random_state=42)
reg_model = LinearRegression()
reg_scores = cross_val_score(reg_model, X_reg, y_reg, cv=kf, scoring="r2")

print("Linear Regression R2 Scores:", reg_scores)
print("Mean R2 Score:", reg_scores.mean())

# Step 4: Load classification dataset
cancer = load_breast_cancer()
X_clf = cancer.data
y_clf = cancer.target

# Step 5: Apply Stratified 5-Fold Cross Validation
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

models = {
    "Logistic Regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000)),
    "KNN": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "SVM": make_pipeline(StandardScaler(), SVC()),
    "Naive Bayes": GaussianNB(),
    "Artificial Neural Network": make_pipeline(
        StandardScaler(),
        MLPClassifier(hidden_layer_sizes=(50,), max_iter=2000, random_state=42)
    )
}

# Step 6: Evaluate each classification model
results = []

for name, model in models.items():
    scores = cross_val_score(model, X_clf, y_clf, cv=skf, scoring="accuracy")
    results.append([name, scores, scores.mean()])

# Step 7: Display results
for name, scores, mean_score in results:
    print("\\nModel:", name)
    print("Fold Accuracy Scores:", scores)
    print("Mean Accuracy:", mean_score)
```

```text
Linear Regression R2 Scores: [0.45260276 0.57320015 0.39144785 0.58428888 0.39081186]
Mean R2 Score: 0.47847030225778475
\nModel: Logistic Regression
Fold Accuracy Scores: [0.97368421 0.94736842 0.96491228 0.99122807 0.99115044]
Mean Accuracy: 0.9736686849868033
\nModel: KNN
Fold Accuracy Scores: [0.98245614 0.94736842 0.93859649 0.98245614 0.96460177]
Mean Accuracy: 0.9630957925787922
\nModel: Decision Tree
Fold Accuracy Scores: [0.92982456 0.86842105 0.88596491 0.93859649 0.92920354]
Mean Accuracy: 0.9104021114733737
\nModel: SVM
Fold Accuracy Scores: [0.99122807 0.94736842 0.97368421 0.99122807 0.98230088]
Mean Accuracy: 0.9771619313771154
\nModel: Naive Bayes
Fold Accuracy Scores: [0.96491228 0.90350877 0.92982456 0.92982456 0.96460177]
Mean Accuracy: 0.9385343890700202
\nModel: Artificial Neural Network
Fold Accuracy Scores: [0.98245614 0.96491228 0.97368421 0.98245614 0.99115044]
Mean Accuracy: 0.9789318428815401
```

```python
#mse_R2score
# Step 1: Import libraries
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error
import matplotlib.pyplot as plt

# Step 2: Load dataset
diabetes = load_diabetes()

X = diabetes.data
y = diabetes.target

# Step 3: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# Step 4: Create Linear Regression model
model = LinearRegression()

# Step 5: Train the model
model.fit(X_train, y_train)

# Step 6: Predict output
y_pred = model.predict(X_test)

# Step 7: Calculate R2 Score
r2 = r2_score(y_test, y_pred)

print("Actual Values:", y_test[:10])
print("Predicted Values:", y_pred[:10])

print("\nR2 Score:", r2)

# Step 8: Calculate Mean Squared Error
mse = mean_squared_error(y_test, y_pred)

print("Mean Squared Error:", mse)

# Step 9: Plot actual vs predicted values
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Values")
plt.ylabel("Predicted Values")
plt.title("Actual vs Predicted Values")
plt.show()
```

```text
Actual Values: [219.  70. 202. 230. 111.  84. 242. 272.  94.  96.]
Predicted Values: [139.5475584  179.51720835 134.03875572 291.41702925 123.78965872
 92.1723465  258.23238899 181.33732057  90.22411311 108.63375858]

R2 Score: 0.4526027629719195
Mean Squared Error: 2900.193628493482
```

```python
#classification evaluation metrics

# Step 1: Import required libraries
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    confusion_matrix, accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score, roc_curve, classification_report
)

# Step 2: Load dataset
data = load_breast_cancer()
X = data.data
y = data.target

# Step 3: Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Step 4: Create and train Logistic Regression model
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000))
model.fit(X_train, y_train)

# Step 5: Make predictions
y_pred = model.predict(X_test)
y_probability = model.predict_proba(X_test)[:, 1]

# Step 6: Calculate confusion matrix values
cm = confusion_matrix(y_test, y_pred, labels=[0, 1])
tn, fp, fn, tp = cm.ravel()

# Step 7: Calculate evaluation metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, zero_division=0)
recall = recall_score(y_test, y_pred, zero_division=0)
specificity = tn / (tn + fp) if (tn + fp) != 0 else 0
f1 = f1_score(y_test, y_pred, zero_division=0)
error_rate = 1 - accuracy
auc = roc_auc_score(y_test, y_probability)

# Step 8: Display results
print("Confusion Matrix:")
print(cm)
print("\\nTrue Positive (TP):", tp)
print("True Negative (TN):", tn)
print("False Positive (FP):", fp)
print("False Negative (FN):", fn)
print("\\nAccuracy:", accuracy)
print("Precision:", precision)
print("Recall / Sensitivity:", recall)
print("Specificity:", specificity)
print("F1 Score:", f1)
print("Classification Error:", error_rate)
print("AUC:", auc)

print("\\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=data.target_names))

# Step 9: Plot ROC Curve
fpr, tpr, thresholds = roc_curve(y_test, y_probability)
plt.plot(fpr, tpr, label="ROC Curve (AUC = %.3f)" % auc)
plt.plot([0, 1], [0, 1], linestyle="--", label="Random Classifier")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve")
plt.legend()
plt.show()
```

```text
Confusion Matrix:
[[41  1]
 [ 1 71]]
\nTrue Positive (TP): 71
True Negative (TN): 41
False Positive (FP): 1
False Negative (FN): 1
\nAccuracy: 0.9824561403508771
Precision: 0.9861111111111112
Recall / Sensitivity: 0.9861111111111112
Specificity: 0.9761904761904762
F1 Score: 0.9861111111111112
Classification Error: 0.01754385964912286
AUC: 0.9953703703703703
\nClassification Report:
              precision    recall  f1-score   support

   malignant       0.98      0.98      0.98        42
      benign       0.99      0.99      0.99        72

    accuracy                           0.98       114
   macro avg       0.98      0.98      0.98       114
weighted avg       0.98      0.98      0.98       114
```

```python
#accuracy
from sklearn.metrics import accuracy_score

# Actual values
y_test = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0]

# Predicted values
y_pred = [1, 0, 1, 0, 0, 0, 1, 0, 1, 1]

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy * 100, "%")
```

```text
Accuracy: 80.0 %
```

```python
#confusionmatrix
# Import libraries
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

# Actual dataset
y_test = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0]

# Predicted dataset
y_pred = [1, 0, 1, 0, 0, 0, 1, 0, 1, 1]

# Calculate confusion matrix
cm = confusion_matrix(y_test, y_pred)

print("Confusion Matrix:")
print(cm)

# Calculate Accuracy
accuracy = accuracy_score(y_test, y_pred)

# Calculate Precision
precision = precision_score(y_test, y_pred)

# Calculate Recall
recall = recall_score(y_test, y_pred)

# Calculate F1 Score
f1 = f1_score(y_test, y_pred)

# Display results
print("\nAccuracy:", accuracy)
print("Accuracy (%):", accuracy * 100)

print("\nPrecision:", precision)
print("Precision (%):", precision * 100)

print("\nRecall:", recall)
print("Recall (%):", recall * 100)

print("\nF1 Score:", f1)
print("F1 Score (%):", f1 * 100)
```

```text
Confusion Matrix:
[[4 1]
 [1 4]]

Accuracy: 0.8
Accuracy (%): 80.0

Precision: 0.8
Precision (%): 80.0

Recall: 0.8
Recall (%): 80.0

F1 Score: 0.8
F1 Score (%): 80.0
```

```python
#precision
from sklearn.metrics import precision_score

# Actual values
y_test = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0]

# Predicted values
y_pred = [1, 0, 1, 0, 0, 0, 1, 0, 1, 1]

# Calculate precision
precision = precision_score(y_test, y_pred)

print("Precision:", precision)
print("Precision (%):", precision * 100)
```

```text
Precision: 0.8
Precision (%): 80.0
```

```python
#recall
from sklearn.metrics import recall_score

# Actual values
y_test = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0]

# Predicted values
y_pred = [1, 0, 1, 0, 0, 0, 1, 0, 1, 1]

# Calculate recall
recall = recall_score(y_test, y_pred)

print("Recall:", recall)
print("Recall (%):", recall * 100)
```

```text
Recall: 0.8
Recall (%): 80.0
```

```python
#f1score
from sklearn.metrics import f1_score

# Actual values
y_test = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0]

# Predicted values
y_pred = [1, 0, 1, 0, 0, 0, 1, 0, 1, 1]

# Calculate F1 Score
f1 = f1_score(y_test, y_pred)

print("F1 Score:", f1)
print("F1 Score (%):", f1 * 100)
```

```text
F1 Score: 0.8
F1 Score (%): 80.0
```

```python
#silhouette
# Import required libraries
from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
import matplotlib.pyplot as plt

# Load dataset
iris = load_iris()
X = iris.data

# Scale the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply K-Means clustering
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
labels = kmeans.fit_predict(X_scaled)

# Calculate Silhouette Score
score = silhouette_score(X_scaled, labels)

print("Silhouette Score:", score)

# Display clusters
plt.scatter(
    X_scaled[:, 0],
    X_scaled[:, 1],
    c=labels,
    cmap="viridis"
)
plt.xlabel("Sepal Length (Scaled)")
plt.ylabel("Sepal Width (Scaled)")
plt.title("K-Means Clustering")
plt.show()
```

```text
Silhouette Score: 0.45994823920518635
```
