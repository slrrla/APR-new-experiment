
from qiskit_machine_learning.datasets import ad_hoc_data

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10
random_seed = 10598
shots = 10000

returned = ad_hoc_data(training_size=training_dataset_size,
                       test_size=testing_dataset_size,
                       gap=0.3,
                       n=feature_dim,
                       plot_data=True)

# handle both 3-tuple and 4-tuple return shapes
if isinstance(returned, tuple) and len(returned) == 4:
    sample_Total, training_input, test_input, class_labels = returned
else:
    # assume the 3-tuple (training_input, test_input, class_labels)
    training_input, test_input, class_labels = returned
    sample_Total = None  # or compute/derive if you need it

# continue with training_input, test_input, class_labels...
