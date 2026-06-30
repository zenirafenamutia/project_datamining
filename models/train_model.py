import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)


class TrainModel:

    def __init__(self, path="data/dataset.csv"):

        self.df = pd.read_csv(path)

        self.X = self.df.drop("Kelulusan", axis=1)
        self.y = self.df["Kelulusan"]

        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            self.X,
            self.y,
            test_size=0.30,
            random_state=42,
            stratify=self.y
        )

        self.models = {

            "Decision Tree": DecisionTreeClassifier(
                max_depth=4,
                random_state=42
            ),

            "Random Forest": RandomForestClassifier(
                n_estimators=100,
                random_state=42
            ),

            "Naive Bayes": GaussianNB(),

            "KNN": KNeighborsClassifier(
                n_neighbors=5
            )

        }

    def train(self, model_name):

        model = self.models[model_name]

        model.fit(self.X_train, self.y_train)

        pred = model.predict(self.X_test)

        hasil = {

            "model": model,

            "accuracy": accuracy_score(self.y_test, pred),

            "precision": precision_score(self.y_test, pred),

            "recall": recall_score(self.y_test, pred),

            "f1": f1_score(self.y_test, pred),

            "confusion_matrix": confusion_matrix(
                self.y_test,
                pred
            ),

            "prediction": pred,

            "feature_importance": getattr(
                model,
                "feature_importances_",
                None
            )

        }

        return hasil

    def get_dataset(self):

        return self.df