# step - 1 -> import ml model
import pandas as pd
import pickle
import pathlib
BASE_DIR = pathlib.Path(__file__).resolve().parent

with open(BASE_DIR / "model.pkl", "rb") as f:
    model = pickle.load(f)

# MLFLOW SOFTWARE
MODEL_VERSION = "1.0.0"

# get class labels from model probabilities to class names
class_labels = model.classes_.tolist()




def predict_output(user_input: dict):
    input_df = pd.DataFrame([user_input])
    predicted_class = model.predict(input_df)[0]

    probabilities = model.predict_proba(input_df)[0]
    confidence = max(probabilities)

    class_probs = dict(
        zip(
            class_labels,
            map(lambda p: round(float(p), 4), probabilities)
        )
    )
    # output = model.predict(input_df)[0]
    return {
        "predicted_category": predicted_class,
        "confidence": round(float(confidence), 4),
        "class_probabilities": class_probs
    }




