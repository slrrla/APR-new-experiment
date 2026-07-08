from qiskit_machine_learning.datasets import ad_hoc_data
import matplotlib.pyplot as plt

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10
random_seed = 10598
shots = 10000

# Generate the dataset without plotting
sample_Total, training_input, test_input, class_labels = ad_hoc_data(
    training_size=training_dataset_size,
    test_size=testing_dataset_size,
    gap=0.3,
    n=feature_dim
)

# Optionally, you can plot the data separately using matplotlib
# This part is just an example of how to plot the data after fetching it
plt.figure(figsize=(8, 6))
plt.scatter(training_input[:, 0], training_input[:, 1], c='blue', label='Training Data')
plt.scatter(test_input[:, 0], test_input[:, 1], c='orange', label='Testing Data')
plt.title('Ad Hoc Data Visualization')
plt.xlabel('Feature 1')
plt.ylabel('Feature 2')
plt.legend()
plt.show()