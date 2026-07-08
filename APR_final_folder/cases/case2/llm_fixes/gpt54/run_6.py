sample_Total, training_input, test_input, class_labels = ad_hoc_data(...)


from qiskit_machine_learning.datasets import ad_hoc_data

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10

# Use the current function result as a single object first,
# then inspect/unpack according to the installed version.
dataset = ad_hoc_data(
    training_size=training_dataset_size,
    test_size=testing_dataset_size,
    gap=0.3,
    n=feature_dim,
    plot_data=True,
)

# Backward/forward compatible handling
if isinstance(dataset, tuple):
    if len(dataset) == 4:
        sample_total, training_input, test_input, class_labels = dataset
    elif len(dataset) == 3:
        training_input, test_input, class_labels = dataset
        sample_total = None
    else:
        raise ValueError(f"Unexpected number of return values from ad_hoc_data: {len(dataset)}")
else:
    raise TypeError("Unexpected return type from ad_hoc_data")

print("sample_total:", sample_total)
print("training_input keys:", training_input.keys())
print("test_input keys:", test_input.keys())
print("class_labels:", class_labels)


training_input, test_input, class_labels = ad_hoc_data(...)



- To confirm the exact API for your environment, inspect: