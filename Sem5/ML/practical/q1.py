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
