import numpy as np
import tensorflow as tf
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Dense, Input
from tensorflow.keras.optimizers import Adam
from tensorflow.keras import backend as K

# Custom R2 metric
def R2_Score(y_true, y_pred):
    ss_res = K.sum(K.square(y_true - y_pred))
    ss_tot = K.sum(K.square(y_true - K.mean(y_true)))
    return 1 - ss_res / (ss_tot + K.epsilon())

class MultiOutputANNRegressor:
    def __init__(self, hidden_layers=[128, 64, 32, 16], lr=0.001, l2_reg=0.0):
        print("Initializing: ANN-2 (Multi-output Regressor)")
        self.hidden_layers = hidden_layers
        self.lr = lr
        self.l2_reg = l2_reg
        self.model = None
        self.scaler_X = None
        self.scaler_Y = None

    def preprocess(self, X, Y, test_size=0.2, random_state=42):
        """Train-test split + scaling"""
        X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=test_size, random_state=random_state)
        print("Train-Test Split: ANN-2")
        
        self.scaler_X = StandardScaler()
        self.scaler_Y = StandardScaler()
        
        X_train_scaled = self.scaler_X.fit_transform(X_train)
        X_test_scaled = self.scaler_X.transform(X_test)
        
        Y_train_scaled = self.scaler_Y.fit_transform(Y_train)
        Y_test_scaled = self.scaler_Y.transform(Y_test)
        
        return X_train_scaled, X_test_scaled, Y_train_scaled, Y_test_scaled

    def build_model(self, input_dim, n_outputs):
        """Build multi-output regression ANN"""
        print("Building Multi-output Regressor: ANN-2")
        inp = Input(shape=(input_dim,))
        x = inp
        for units in self.hidden_layers:
            x = Dense(units, activation='relu', kernel_regularizer=tf.keras.regularizers.l2(self.l2_reg))(x)
        
        outputs = [Dense(1, activation='linear', name=f'out{i+1}')(x) for i in range(n_outputs)]
        model = Model(inputs=inp, outputs=outputs)
        model.compile(optimizer=Adam(self.lr), loss='mse', metrics=[R2_Score])
        return model

    def fit(self, X, Y, epochs=50, batch_size=32, validation_split=0.1, verbose=0):
        """Train model"""
        X_train, X_test, Y_train, Y_test = self.preprocess(X, Y)
        n_outputs = Y.shape[1]
        self.model = self.build_model(X_train.shape[1], n_outputs)
        print("Training Multi-output Regressor: ANN-2")
        
        self.model.fit(X_train, [Y_train[:, i] for i in range(n_outputs)],
                       validation_split=validation_split,
                       epochs=epochs,
                       batch_size=batch_size,
                       verbose=verbose)
        
        self.X_test = X_test
        self.Y_test = Y_test
        metrics, all_preds = self.evaluate(); 
        print("Test R2:", np.round(metrics['R2'],4))
        print("\nTest MSE:", np.round(metrics['MSE'],4))
        print("\nTest RMSE:", np.round(metrics['RMSE'],4))

    def predict(self, X_new):
        """Predict in original scale"""
        X_scaled = self.scaler_X.transform(X_new)
        preds_scaled = self.model.predict(X_scaled, verbose=0)
        preds_array = np.column_stack(preds_scaled)
        preds_original = self.scaler_Y.inverse_transform(preds_array)
        return preds_original

    def evaluate(self, X=None, Y=None):
        """Compute R2, MSE, RMSE per output"""
        if X is None or Y is None:
            X = self.X_test
            Y = self.Y_test
        
        preds_scaled = self.model.predict(X, verbose=0)
        preds_array = np.column_stack(preds_scaled)
        preds_original = self.scaler_Y.inverse_transform(preds_array)
        Y_original = self.scaler_Y.inverse_transform(Y)
        
        n_outputs = preds_array.shape[1]
        metrics = {'R2': [], 'MSE': [], 'RMSE': []}
        
        for i in range(n_outputs):
            y_true = Y_original[:, i]
            y_pred = preds_original[:, i]
            mse = np.mean((y_true - y_pred)**2)
            rmse = np.sqrt(mse)
            ss_res = np.sum((y_true - y_pred)**2)
            ss_tot = np.sum((y_true - np.mean(y_true))**2)
            r2 = 1 - ss_res / (ss_tot + 1e-8)
            
            metrics['R2'].append(r2)
            metrics['MSE'].append(mse)
            metrics['RMSE'].append(rmse)
        
        return metrics, preds_original
