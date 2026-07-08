
from qiskit_machine_learning.datasets import ad_hoc_data

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10
shots = 10000

returned = ad_hoc_data(
    training_size=training_dataset_size,
    test_size=testing_dataset_size,
    gap=0.3,
    n=feature_dim,      # if your installed version uses a different param name (e.g. n_dim), adjust accordingly
    plot_data=True
)

# Handle either 3- or 4-value return signatures
if len(returned) == 4:
    sample_Total, training_input, test_input, class_labels = returned
else:
    training_input, test_input, class_labels = returned
    # optionally construct sample_Total if you need it:
    # training_input and test_input are dicts keyed by class label — merge them into one dict
    sample_Total = {}
    sample_Total.update(training_input)
    sample_Total.update(test_input)

# Now use training_input, test_input, class_labels, and sample_Total as needed
