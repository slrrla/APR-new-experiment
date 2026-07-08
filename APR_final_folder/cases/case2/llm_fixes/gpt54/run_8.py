sample_Total, training_input, test_input, class_labels


from qiskit_machine_learning.datasets import ad_hoc_data
from qiskit.utils import algorithm_globals

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10
random_seed = 10598

# Set reproducibility for Qiskit-generated randomness
algorithm_globals.random_seed = random_seed

# Generate dataset
sample_total, training_input, test_input, class_labels = ad_hoc_data(
    training_size=training_dataset_size,
    test_size=testing_dataset_size,
    n=feature_dim,
    gap=0.3,
    plot_data=False,
)

print("Sample data shape:", sample_total.shape if hasattr(sample_total, "shape") else type(sample_total))
print("Training classes:", training_input.keys() if hasattr(training_input, "keys") else type(training_input))
print("Test classes:", test_input.keys() if hasattr(test_input, "keys") else type(test_input))
print("Class labels:", class_labels)


data = ad_hoc_data(
    training_size=training_dataset_size,
    test_size=testing_dataset_size,
    n=feature_dim,
    gap=0.3,
    plot_data=False,
)
print(type(data))
print(data)