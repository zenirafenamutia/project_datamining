from models.train_model import TrainModel

tm = TrainModel()

hasil = tm.train("Decision Tree")

print("=" * 40)
print("MODEL :", "Decision Tree")
print("=" * 40)

print("Accuracy :", hasil["accuracy"])
print("Precision :", hasil["precision"])
print("Recall :", hasil["recall"])
print("F1 :", hasil["f1"])

print("\nConfusion Matrix")
print(hasil["confusion_matrix"])