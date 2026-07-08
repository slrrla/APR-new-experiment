from qiskit_machine_learning.datasets import ad_hoc_data
import matplotlib.pyplot as plt

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10
random_seed = 10598
shots = 10000

sample_Total, training_input, test_input, class_labels = ad_hoc_data(
    training_size=training_dataset_size,
    test_size=testing_dataset_size,
    gap=0.3,
    n=feature_dim
)

# Optional: Visualize the training data
plt.scatter(training_input['x'][:, 0], training_input['x'][:, 1], c=training_input['y'], cmap='viridis')
plt.title('Training Data Visualization')
plt.xlabel('Feature 1')
plt.ylabel('Feature 2')
plt.show()