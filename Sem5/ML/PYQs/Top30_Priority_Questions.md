# ML · Top 30 Priority PYQs (cram list)

Selected from `ML_PYQ_Question_Bank.md`. Ordered by priority: Tier 1 first. If time runs short, stop at the end of a tier.

Selection logic: topics asked in 5–6 of 6 papers first (Naive Bayes, classification metrics, neural networks, logistic regression, regression), then high-frequency topics (trees, PCA, SVM, k-means, hierarchical, k-NN). The 2025 paper is the only one on the current syllabus, so its questions get extra weight.

Format of each entry: source · marks · topic. Questions are reproduced as printed. Printing slips are noted under each one.

**Time guide:** about 12 min for 10-mark items, 8–10 min for 5–7 mark items, 5 min for 3–4 mark items.

---

## TIER 1 · Asked in 5–6 of 6 papers (questions 1–16)

### 1. Naive Bayes: numerical, purchase prediction
**2025 · Sr. 2336 · Q2(b) · 10 marks · about 12 min**

Consider the following table of customer transaction data, with the "Purchase" attribute representing the class label:

| Product | Price | Quantity | Day | Purchase |
|---|---|---|---|---|
| Laptop | high | 1 | Weekday | Yes |
| Headphones | low | 2 | Weekend | No |
| Mouse | low | 3 | Weekday | Yes |
| Keyboard | low | 1 | Weekend | Yes |
| Monitor | high | 1 | Weekday | No |
| Laptop | high | 1 | Weekend | Yes |
| Headphones | low | 1 | Weekday | No |
| Mouse | low | 2 | Weekend | Yes |
| Keyboard | low | 1 | Weekday | No |
| Monitor | high | 1 | Weekend | Yes |

Using this dataset, train a Naive Bayes classifier and predict the class label "Purchase" for a new instance with the following attribute values: Product = Headphones, Price = low, Quantity = 1, Day = Weekday.

---

### 2. Naive Bayes: buys-computer dataset
**2019 · Sr. 2645 · Q2 · 10 marks · about 12 min**

Using Naive Bayes classification rule for the following training data, predict whether an old student having high income and excellent credit rating will buy a computer or not.

| Id | Age | Income | Student | Credit Rating | Buys Computer |
|---|---|---|---|---|---|
| 1 | Young | High | No | Fair | No |
| 2 | Young | High | No | Excellent | No |
| 3 | Middle | High | No | Fair | Yes |
| 4 | Old | Medium | No | Fair | Yes |
| 5 | Old | Low | Yes | Fair | Yes |
| 6 | Old | Low | Yes | Excellent | No |
| 7 | Middle | Low | Yes | Excellent | Yes |
| 8 | Young | Medium | No | Fair | No |
| 9 | Young | Low | Yes | Fair | Yes |
| 10 | Old | Medium | Yes | Fair | Yes |
| 11 | Young | Medium | Yes | Excellent | Yes |
| 12 | Middle | Medium | No | Excellent | Yes |
| 13 | Middle | High | Yes | Fair | Yes |
| 14 | Old | Medium | No | Excellent | No |

*Note: "an old student" gives Age = Old and Student = Yes, so all four attributes are specified.*

---

### 3. Naive Bayes: car theft, query {RED, DOMESTIC, SUV}
**2024 · Sr. 3143 · Q4(a) · 5 marks · about 8 min**

Apply Naive Bayesian Classifier to predict whether a car is stolen or not with features {Color: RED, Origin: Domestic, Typer: SUV} based on given dataset.

| Color | Type | Origin | Stolen |
|---|---|---|---|
| RED | SPORTS | DOMESTIC | YES |
| RED | SPORTS | DOMESTIC | NO |
| RED | SPORTS | DOMESTIC | YES |
| YELLOW | SPORTS | DOMESTIC | NO |
| YELLOW | SPORTS | IMPORTED | YES |
| YELLOW | SUV | IMPORTED | NO |
| YELLOW | SUV | IMPORTED | YES |
| YELLOW | SUV | DOMESTIC | NO |
| RED | SUV | IMPORTED | NO |
| RED | SPORTS | IMPORTED | YES |

*Note: "Typer" is a typo in the paper for "Type". Same dataset as 2023 Q7(b), with the query Red Domestic SUV.*

---

### 4. Naive Bayes: definition and key assumption
**2025 · Sr. 2336 · Q2(a) · 5 marks · about 6 min**

Define the Naive Bayes Classifier and its mathematical formulation. Enumerate the key assumption underlying the Naive Bayes classifier.

---

### 5. Confusion matrix: medical test (TPR, specificity, accuracy)
**2025 · Sr. 2336 · Q1(c) · 5 marks · Section A · about 8 min**

A medical test was conducted on 500 individuals, out of which 400 were healthy, and 100 were truly sick. Among the sick individuals, only 70 tested positive test result, while the rest received a negative result. For the healthy individuals, 25 tested positive, and 375 received a negative result. Construct a confusion matrix for the results mentioned above. Calculate the True Positive Rate (TPR), Specificity, and Accuracy of the test.

---

### 6. Confusion matrix: accuracy, precision, recall
**2023 · Sr. 4835 · Q1(i) · 6 marks · Section A · about 8 min**

Consider the Confusion matrix given below:

| | | Actual: True | Actual: False |
|---|---|---|---|
| **Predicted Values** | True | 10 | 11 |
| | False | 4 | 20 |

Compute:
(i) Accuracy
(ii) Precision
(iii) Recall

*Note: Rows are predicted values and columns are actual values, the transpose of the layout many books use. Read the table that way.*

---

### 7. Confusion matrix: influenza, precision and recall
**2022 · Sr. 1262 · Q7(ii) · 6 marks · about 8 min**

Assume a total of 1,000 patients are tested for influenza; 900 are found to be healthy, while 100 are found to be sick. A test resulted in 60 being positive and 40 being negative for the sick persons. The same test was positive for 120 and negative for 780 in healthy adults. Construct a confusion matrix for the data and determine precision and recall.

---

### 8. Confusion matrix: Covid (TPR, FPR, specificity, sensitivity)
**2024 · Sr. 3143 · Q1(a) · 5 marks · Section A · about 8 min**

Consider a scenario where 6000 patients are tested for Covid positive. Out of which 5000 are actually Covid negative and 1000 are actually Covid positive. For covid positive patients the test however gave positive indication for 700 only and for covid negative patients, the test gave positive indication for 200 patients. Construct a confusion matrix for above scenario and find the values of True Positive Rate (TPR), False Positive Rate (FPR), Specificity, Sensitivity metrics.

---

### 9. Cross-validation: hold-out vs k-fold, 5-fold on 50 instances
**2025 · Sr. 2336 · Q4(a) · 5 marks · Section B · about 8 min**

What do you understand by Cross-Validation? How is it different from the Hold-out method?

Consider a dataset consisting of 50 instances. In the context of 5-fold cross-validation, answer the following:
(i) How many iterations of training will be conducted?
(ii) What will be the size of the training and testing sets for each iteration?
(iii) Describe how the accuracy of the classifier is calculated during 5-fold cross-validation.

*Note: The (5) mark is printed after the first two sentences. Sub-parts (i)–(iii) have no marks of their own.*

---

### 10. Backpropagation: 2-2-2 network with sigmoid (numerical)
**2022 · Sr. 1262 · Q5 · 10 marks · about 12 min**

Consider the following neural network with initial weights, biases, and training input / outputs as mentioned.

Given the inputs i1 = 0.05, i2 = 0.10, determine the values of output nodes o1 and o2. Also calculate the prediction error E_total if the actual output values o1 and o2 are 0.01 and 0.99 respectively. Use Sigmoid as the activation function for the hidden as well as the output layers.

**Figure (described):** 2-2-2 feed-forward network. Inputs i1 (0.05) and i2 (0.10); hidden nodes h1, h2; outputs o1 (target 0.01) and o2 (target 0.99). Input-to-hidden weights: i1→h1 = 0.15, i1→h2 = 0.20, i2→h1 = 0.25, i2→h2 = 0.30. Hidden-to-output weights: h1→o1 = 0.40, h1→o2 = 0.45, h2→o1 = 0.50, h2→o2 = 0.55. Bias b1 = 0.35 feeds h1 and h2; bias b2 = 0.60 feeds o1 and o2.

*Note: This is Matt Mazur's well-known example. Read by label position, the crossing weights are i1→h2 = 0.20, i2→h1 = 0.25, h1→o2 = 0.45, h2→o1 = 0.50, which gives o1 = 0.7569, o2 = 0.7677, E_total = 0.3037. State which reading you use.*

---

### 11. Feedforward network: two-input network, sigmoid
**2024 · Sr. 3143 · Q6(a) · 7 marks · Section B · about 10 min**

For given input values of x1 and x2 as 0.3 and 0.5 respectively, determine the values of output nodes y1 and y2. Use bias b1 = 0.5 and b2 = 0.5. Use sigmoid as the activation function for hidden as well as output layer.

**Figure (described):** 2-2-2 feed-forward network: inputs x1, x2; hidden nodes h1, h2; outputs y1, y2. Input-to-hidden edges: x1→h1 "w1=0.1", x1→h2 "w2=0.2", x2→h1 "w3=0.3", x2→h2 "w4=0.4". Hidden-to-output edges (labels as printed, reusing w2–w4): h1→y1 "w4=0.4", h1→y2 "w2=0.2", h2→y1 "w3=0.3", h2→y2 "w4=0.4". No bias nodes are drawn; the text gives b1 and b2.

*Note: Use the number printed on each edge. b1 is presumably the hidden-layer bias and b2 the output-layer bias.*

---

### 12. Backpropagation algorithm (theory)
**2019 · Sr. 2645 · Q7(a) · 6 marks · Section B · about 9 min**

Explain Back-propagation algorithm for multilayer perceptron.

*Same question as 2023 Q5(b).*

---

### 13. Single-layer neural network output, sigmoid
**2025 · Sr. 2336 · Q7(c) · 5 marks · Section B · about 6 min**

Calculate the output of a single-layer neural network with two input neurons and one output neuron. The input feature vector is (x1, x2) = (0.7, 0.3), the weight vector is [w1, w2] = [0.5, -0.2], and the bias is 0.1. Use the sigmoid function as the activation function.

---

### 14. Binary sigmoid: formula and derivative
**2023 · Sr. 4835 · Q1(b) · 3 marks · Section A · about 5 min**

Give a formula for the binary sigmoid activation function. Also obtain the first derivative of this function.

*Same question as 2019 Q1(j).*

---

### 15. Logistic regression: one gradient-descent update, 2 features
**2022 · Sr. 1262 · Q2(ii) · 6 marks · about 9 min**

Consider the dataset given below having two input variables x1, x2 and one output variable y. Update the coefficients θ0, θ1 and θ2 using gradient descent for the logistic regression model. Assume the learning rate = 0.3 and the initial values of coefficients as θ0 = -0.5, θ1 = 1, and θ2 = -1. Perform one iteration of gradient descent.

| x1 | 1 | 3 | 8 | 6 |
|---|---|---|---|---|
| x2 | 2 | 5 | 3 | 2 |
| y | 0 | 0 | 1 | 1 |

---

### 16. Logistic regression: predicted probability
**2025 · Sr. 2336 · Q5(c) · 5 marks · Section B · about 8 min**

The provided regression coefficients show a multiple logistic regression model used to predict the risk of sudden death. Using these coefficients calculate the predicted probability of death for a man with Diastolic blood pressure of 130 mmHg, Cholesterol of 280 mg/100mL, and Glucose of 120 mg/100mL.

| Risk Factor | Regression Coefficient |
|---|---|
| Constant term (β0) | -17.2 |
| Blood Pressure (mm Hg) (β1) | 0.112 |
| Cholesterol (mg/100 mL) (β2) | 0.0071 |
| Glucose (mg/100 mL) (β3) | 0.0075 |

*Note: The URL stamped after "120 mg/100mL." is a watermark, not part of the question.*

---

## TIER 2 · High-frequency topics (questions 17–30)

### 17. Logistic regression: cost function
**2023 · Sr. 4835 · Q1(a) · 3 marks · Section A · about 5 min**

Explain the cost function of logistic regression.

*Same as 2019 Q1(e): "Write the expression for cost function of logistic regression and explain it."*

---

### 18. Decision tree: entropy criterion, purchase dataset
**2025 · Sr. 2336 · Q6(b) · 10 marks · Section B · about 12 min**

Consider the following customer purchase dataset for an e-commerce platform:

| Customer ID | Purchase | Age Group | Income Level | Purchase |
|---|---|---|---|---|
| 1 | Yes | Young | High | Yes |
| 2 | No | Middle | Low | No |
| 3 | Yes | Senior | High | Yes |
| 4 | No | Young | Low | No |
| 5 | Yes | Middle | High | No |
| 6 | No | Senior | Low | Yes |
| 7 | Yes | Young | High | Yes |
| 8 | No | Middle | Low | No |

Using the Entropy criterion construct a decision tree.

*Note: The paper prints two columns headed "Purchase". The second is an input attribute and the last is the class label. They differ only for customers 5 and 6.*

---

### 19. Decision tree: information gain when A2 is the root
**2023 · Sr. 4835 · Q1(e) · 6 marks · Section A · about 9 min**

Consider the following data. Find the information gain if A2 is selected as the root of the decision tree.

| A1 | A2 | A3 | Class |
|---|---|---|---|
| True | Hot | High | No |
| True | Hot | High | No |
| False | Hot | High | Yes |
| False | Cool | Normal | Yes |
| False | Cool | Normal | Yes |
| True | Cool | High | No |
| True | Hot | High | No |
| True | Hot | Normal | Yes |
| False | Cool | Normal | Yes |
| False | Cool | High | Yes |

---

### 20. Linear regression: OLS, predict at age 21
**2025 · Sr. 2336 · Q3(b) · 10 marks · Section B · about 12 min**

Given the following dataset of ages and test scores for a group of students, fit a linear regression model using the ordinary least squares method. Determine the residual error for the best-fit line. Create a linear regression model for this data and predict the test score for a student with an age of 21.

| Age (x) | Test Score (y) |
|---|---|
| 16 | 85 |
| 18 | 90 |
| 20 | 92 |
| 22 | 88 |
| 24 | 95 |
| 26 | 92 |

---

### 21. Least squares: line of best fit, predict at x = 11
**2023 · Sr. 4835 · Q1(g) · 4 marks · Section A · about 7 min**

Find the line of best fit using least square regression method, given the following data:

| x | y |
|---|---|
| 2 | 6 |
| 6 | 13 |
| 10 | 28 |
| 12 | 30 |

Predict the value of y for the test data x = 11.

---

### 22. Ridge regularization: λ → 0 and λ → ∞
**2025 · Sr. 2336 · Q3(a) · 5 marks · Section B · about 7 min**

Explain how changing the tuning parameter (X) in ridge regression affects the model.
(i) What happens if λ → 0?
(ii) What happens if λ → ∞?

*Note: The tuning parameter is printed as "(X)". Parts (i) and (ii) show it is λ.*

---

### 23. Gradient descent: linear regression, two iterations
**2019 · Sr. 2645 · Q4(a) · 5 marks · Section B · about 9 min**

Find the linear regression coefficients using gradient descent method for the following dataset when learning rate = 0.1. Carry out the process for 2 iterations.

| X | Y |
|---|---|
| 0 | 2 |
| 1 | 3 |
| 2 | 5 |
| 3 | 4 |
| 4 | 6 |

*Note: No initial coefficients are given. State your starting values (commonly 0).*

---

### 24. PCA: concept and steps
**2025 · Sr. 2336 · Q7(a) · 5 marks · Section B · about 8 min**

What do you understand by Principal Component Analysis (PCA)? Enumerate the steps involved in performing PCA.

---

### 25. PCA: dimension reduction and steps
**2024 · Sr. 3143 · Q1(e) · 5 marks · Section A · about 7 min**

How PCA (Principal Component Analysis) algorithm helps in dimension reduction in machine learning? Write the steps of PCA algorithm.

---

### 26. SVM: support vectors and non-separable data
**2025 · Sr. 2336 · Q5(a) · 5 marks · Section B · about 7 min**

For a maximal margin classifier, which points of the training set are called as support vectors? Discuss the capability of this classifier for data which is not linearly separable.

---

### 27. K-means: steps and main drawback
**2025 · Sr. 2336 · Q1(f) · 5 marks · Section A · about 7 min**

Describe the steps followed to cluster data using k-means algorithm. What is the main drawback of this algorithm?

---

### 28. K-means: one iteration, objects 2 and 5 as initial centres
**2024 · Sr. 3143 · Q1(c) · 5 marks · Section A · about 9 min**

Cluster the following set of data objects in two clusters by applying one iteration of k-means algorithm. Treat objects 2 and 5 as initial cluster centres. Use Euclidean distance as the distance metric. Determine updated cluster centre coordinates.

| Object Number | X-coordinate | Y-coordinate |
|---|---|---|
| 1 | 2 | 4 |
| 2 | 4 | 6 |
| 3 | 6 | 8 |
| 4 | 10 | 4 |
| 5 | 12 | 4 |

---

### 29. Hierarchical clustering: complete linkage, dendrogram
**2025 · Sr. 2336 · Q4(b) · 10 marks · Section B · about 12 min**

Consider the following dataset representing customer behaviour metrics for an online retail platform:

| Customer | Average Order Value | Purchase Frequency |
|---|---|---|
| C1 | 0.85 | 0.62 |
| C2 | 0.45 | 0.78 |
| C3 | 0.92 | 0.55 |
| C4 | 0.38 | 0.43 |
| C5 | 0.73 | 0.81 |
| C6 | 0.56 | 0.67 |

Using the Complete Linkage hierarchical clustering method calculate the distance matrix using Euclidean distance and construct a dendrogram showing the hierarchical clustering process.

*Similar: 2024 Q2(b), which has 4 points, if you want a shorter version to practise.*

---

### 30. k-NN: k = 3, Euclidean distance
**2025 · Sr. 2336 · Q1(e) · 5 marks · Section A · about 7 min**

Apply the K-nearest neighbor algorithm on the following dataset with K=3 to predict the class label for a new data point X with Feature A=3 ad Feature B = 6.

(Use the Euclidean distance metric)

| Feature A | Feature B | Class |
|---|---|---|
| 5 | 8 | Negative |
| 6 | 5 | Negative |
| 2 | 3 | Positive |
| 1 | 4 | Positive |

*Note: The paper prints "ad" for "and".*

---

## Not covered by this list (syllabus topics with no PYQ yet)

Revise these from notes, since no past paper tests them. Each is quick:
- Feature scaling: normalization vs standardization
- Regression evaluation metrics: MSE, RMSE, MAE, R²
- Clustering approaches and distance metrics
- Perceptron weight update rule (Unit 4), which is only partly covered above (see 2023 Q5(a) and 2019 Q7(b) in the bank)
