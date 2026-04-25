import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Example human scores (ground truth)
y_true = np.array([8, 6, 9, 7, 5])

# Model predicted scores
y_pred = np.array([7.5, 6.2, 8.7, 6.8, 5.5])

# -----------------------------
# 1. Mean Absolute Error (MAE)
# -----------------------------
mae = mean_absolute_error(y_true, y_pred)

# -----------------------------
# 2. RMSE
# -----------------------------
rmse = np.sqrt(mean_squared_error(y_true, y_pred))

# -----------------------------
# 3. Accuracy with tolerance
# -----------------------------
tolerance = 1  # within 1 mark

correct = np.sum(np.abs(y_true - y_pred) <= tolerance)
accuracy = correct / len(y_true)

# -----------------------------
# 4. Error Rate
# -----------------------------
error_rate = 1 - accuracy

print("MAE:", mae)
print("RMSE:", rmse)
print("Accuracy:", accuracy)
print("Error Rate:", error_rate)