from qiskit_machine_learning.datasets import ad_hoc_data

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10

result = ad_hoc_data(
    training_size=training_dataset_size,
    test_size=testing_dataset_size,
    gap=0.3,
    n=feature_dim,
    plot_data=True
)

if len(result) == 4:
    sample_total, training_input, test_input, class_labels = result
elif len(result) == 3:
    training_input, test_input, class_labels = result
    sample_total = None
else:
    raise ValueError("Unexpected return format from ad_hoc_data")
