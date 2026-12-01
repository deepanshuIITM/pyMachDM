import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Dense, Input
from tensorflow.keras.optimizers import Adam

class MultiOutputANN:
    def __init__(self, hidden_layers=[128, 64, 32, 16]):
        print("Initializing: ANN-1 (Multi-output Classifier)")
        self.hidden_layers = hidden_layers
        self.label_encoders = []
        self.model = None
        self.num_classes = []  # Number of classes per output

    def preprocess(self, X, Y):
        """Train-test split + label encoding for multi-output"""
        X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=42)
        n_outputs = Y.shape[1]
        print("Train-Test Split: ANN-1")
        self.label_encoders = []
        self.num_classes = []
        Y_train_enc, Y_test_enc = [], []
        print("label Encoding: ANN-1")
        for i in range(n_outputs):
            le = LabelEncoder()
            
            # Ensure all classes are represented
            classes = np.array([1,2,3,4])
            le.classes_ = classes
            Y_train_enc.append(le.transform(Y_train[:, i]))
            Y_test_enc.append(le.transform(Y_test[:, i]))

            self.label_encoders.append(le)
            self.num_classes.append(len(le.classes_))

        return X_train, X_test, np.array(Y_train_enc), np.array(Y_test_enc)

    def build_model(self, input_dim, n_outputs):
        """Build a multi-head ANN"""
        print("Building Multi-class Classifier: ANN-1")
        inp = Input(shape=(input_dim,))
        x = inp
        for units in self.hidden_layers:
            x = Dense(units, activation='relu')(x)

        # Each output head uses its detected number of classes
        outputs = [Dense(self.num_classes[i], activation='softmax', name=f'out{i+1}')(x)
                   for i in range(n_outputs)]

        model = Model(inputs=inp, outputs=outputs)
        model.compile(optimizer=Adam(0.001),
                      loss='sparse_categorical_crossentropy',
                      metrics=['accuracy'])
        return model

    def fit(self, X, Y, epochs=30, batch_size=32):
        """Train model"""
        X_train, X_test, Y_train, Y_test = self.preprocess(X, Y)
        n_outputs = Y.shape[1]
        self.model = self.build_model(X_train.shape[1], n_outputs)
        print("Training Objective Function Classifier: ANN-1")
        self.model.fit(X_train, [Y_train[i] for i in range(n_outputs)],
                       validation_split=0.1,
                       epochs=epochs,
                       batch_size=batch_size,
                       verbose=0)

        self.evaluate(X_test, [Y_test[i] for i in range(n_outputs)])

    def evaluate(self, X_test, Y_test):
        """Compute Accuracy, Precision, Recall, F1 per output"""
        preds = self.model.predict(X_test, verbose=0)
        n_outputs = len(preds)

        print("\n=== Evaluation Metrics per Output ===")
        for i in range(n_outputs):
            y_true = Y_test[i]
            y_pred = np.argmax(preds[i], axis=1)

            acc = accuracy_score(y_true, y_pred)
            prec = precision_score(y_true, y_pred, average='macro', zero_division=0)
            rec = recall_score(y_true, y_pred, average='macro', zero_division=0)
            f1 = f1_score(y_true, y_pred, average='macro', zero_division=0)

            print(f"Output {i+1}: Accuracy = {acc:.4f}, Precision = {prec:.4f}, Recall = {rec:.4f}, F1 = {f1:.4f}")

    def predict_with_prob(self, X_new):
        """Return predicted classes and probabilities for all outputs"""
        preds = self.model.predict(X_new, verbose=0)
        results = []

        for i, prob in enumerate(preds):
            predicted_class = np.argmax(prob, axis=1)
            results.append({
                "output_index": i + 1,
                "predicted_class": predicted_class,
                "probabilities": prob  # shape (n_samples, num_classes)
            })
        return results

    def inverse_transform_predictions(self, predictions):
        """Convert integer-encoded predictions back to original labels"""
        inverse_results = []
        for res in predictions:
            output_idx = res["output_index"]
            le = self.label_encoders[output_idx - 1]
            original_labels = le.inverse_transform(res["predicted_class"])
            inverse_results.append({
                "output_index": output_idx,
                "predicted_class_original": original_labels,
                "probabilities": res["probabilities"]
            })
        return inverse_results
