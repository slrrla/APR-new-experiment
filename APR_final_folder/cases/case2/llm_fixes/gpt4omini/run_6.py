from qiskit_machine_learning import datasets

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10
random_seed = 10598
shots = 10000

# Updated the import to use the current API
sample_Total, training_input, test_input, class_labels = datasets.ad_hoc_data(training_size=training_dataset_size,
                                                                               test_size=testing_dataset_size,
                                                                               gap=0.3,
                                                                               n=feature_dim,
                                                                               plot_data=True)