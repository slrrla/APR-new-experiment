sample_Total, training_input, test_input, class_labels = ad_hoc_data(...)


import numpy as np
import matplotlib.pyplot as plt

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10
random_seed = 10598
shots = 10000  # kept for compatibility with original code, not used here

rng = np.random.default_rng(random_seed)

# Class labels consistent with common Qiskit examples
class_labels = ["A", "B"]

# Generate simple 2D synthetic data in [0, 2π)
def make_class_samples(num_samples, label_shift=0.0):
    x = rng.uniform(0, 2 * np.pi, size=(num_samples, feature_dim))
    # Nonlinear decision rule similar in spirit to ad hoc datasets
    y = (
        np.sin(x[:, 0] + label_shift) * np.cos(x[:, 1] - label_shift) >= 0
    ).astype(int)
    return x, y

# Build a larger sample pool analogous to sample_Total
total_per_class = training_dataset_size + testing_dataset_size
X_pool, y_pool = make_class_samples(2 * total_per_class)

sample_Total = {
    "A": X_pool[y_pool == 0],
    "B": X_pool[y_pool == 1],
}

# Ensure enough samples per class
def take_n_from_class(X, y, class_id, n):
    class_samples = X[y == class_id]
    if len(class_samples) < n:
        # top up if needed
        extra_X, extra_y = make_class_samples(4 * n)
        class_samples = np.vstack([class_samples, extra_X[extra_y == class_id]])
    return class_samples[:n]

A_train = take_n_from_class(X_pool, y_pool, 0, training_dataset_size)
B_train = take_n_from_class(X_pool, y_pool, 1, training_dataset_size)

# Generate a separate test pool
X_test_pool, y_test_pool = make_class_samples(4 * testing_dataset_size, label_shift=0.3)
A_test = take_n_from_class(X_test_pool, y_test_pool, 0, testing_dataset_size)
B_test = take_n_from_class(X_test_pool, y_test_pool, 1, testing_dataset_size)

training_input = {
    "A": A_train,
    "B": B_train,
}

test_input = {
    "A": A_test,
    "B": B_test,
}

# Optional plotting to mimic plot_data=True
plt.figure(figsize=(6, 5))
plt.scatter(training_input["A"][:, 0], training_input["A"][:, 1], label="A (train)", marker="o")
plt.scatter(training_input["B"][:, 0], training_input["B"][:, 1], label="B (train)", marker="x")
plt.xlabel("x1")
plt.ylabel("x2")
plt.title("Synthetic ad hoc dataset")
plt.legend()
plt.tight_layout()
plt.show()

print("class_labels:", class_labels)
print("training_input['A'].shape:", training_input["A"].shape)
print("training_input['B'].shape:", training_input["B"].shape)
print("test_input['A'].shape:", test_input["A"].shape)
print("test_input['B'].shape:", test_input["B"].shape)


  from qiskit_machine_learning.datasets import ad_hoc_data
  help(ad_hoc_data)