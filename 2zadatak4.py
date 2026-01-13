import pandas as pd

# učitaj CSV sa značajkama
df = pd.read_csv("hog_features.csv")

print("Učitani podaci:")
print(df.head())
print("Dimenzije:", df.shape)

from sklearn.model_selection import train_test_split

# X = značajke, y = oznake
X = df.drop("label", axis=1)
y = df["label"]

# 70% trening, 30% test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

print("Train skup:", X_train.shape)
print("Test skup:", X_test.shape)

from sklearn.linear_model import LogisticRegression

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

print("Logistic Regression model istreniran!")


#zadatak5

from sklearn.metrics import accuracy_score, precision_score, recall_score

# Predikcije na test skupu
y_pred = model.predict(X_test)


accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)

print("\nREZULTATI TESTIRANJA:")
print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)

