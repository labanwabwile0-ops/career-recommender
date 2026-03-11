import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
df = pd.read_csv("career.csv")

# Features (expanded schema)
feature_cols = [
    "favorite_subject",
    "interest_area",
    "skill_level",
    "work_style",
    "career_goal",
    "preferred_industry",
    "personality_trait",
    "extracurriculars",
    "location_preference"
]

X = df[feature_cols]
y = df["career_name"]

# Encode categorical features safely
encoders = {}
for col in feature_cols:
    le = LabelEncoder()
    X.loc[:, col] = le.fit_transform(X[col])   # <-- safe assignment
    encoders[col] = le

# Encode target labels
target_encoder = LabelEncoder()
y_encoded = target_encoder.fit_transform(y)

# Train/test split with stratification (ensures each career appears in both sets)
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
)

# Train model (Random Forest baseline)
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    max_depth=None,
    min_samples_split=2,
    min_samples_leaf=1
)
model.fit(X_train, y_train)

# Save model and encoders
joblib.dump(model, "career_model.pkl")
joblib.dump(encoders, "encoders.pkl")
joblib.dump(target_encoder, "target_encoder.pkl")

# Evaluate
print("Training complete.")
print("Accuracy on test set:", model.score(X_test, y_test))
