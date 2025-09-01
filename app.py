from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

def train_model():
    # Load dataset (I used built-in toy datasets in sci-kit learn package)
    data = load_breast_cancer()
    X, y = data.data, data.target

    # Split into train/test
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Preprocessing (Standard scaling)
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # Train model
    model = RandomForestClassifier(random_state=42)
    model.fit(X_train_scaled, y_train)

    # Evaluate
    y_pred = model.predict(X_test_scaled)
    acc = accuracy_score(y_test, y_pred)
    print(f"Test Accuracy: {acc:.4f}")

    # Save model and scaler
    joblib.dump(model, "breast_cancer_model.pkl")
    joblib.dump(scaler, "scaler.pkl")
    print("Model and scaler saved as breast_cancer_model.pkl and scaler.pkl")

if __name__ == "__main__":
    train_model()
