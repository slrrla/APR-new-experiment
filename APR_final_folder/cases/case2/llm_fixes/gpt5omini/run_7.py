
from qiskit_machine_learning.datasets import ad_hoc_data

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10
gap = 0.3
plot_data = True

result = ad_hoc_data(training_dataset_size, testing_dataset_size, feature_dim, gap=gap, plot_data=plot_data)

# Robust unpacking depending on returned tuple length:
if isinstance(result, tuple):
    if len(result) == 4:
        sample_Total, training_input, test_input, class_labels = result
    elif len(result) == 3:
        # older/newer API may omit sample_Total or return a different ordering
        training_input, test_input, class_labels = result
        sample_Total = None
    else:
        raise RuntimeError(f"Unexpected ad_hoc_data return shape: {len(result)}")
else:
    raise RuntimeError("ad_hoc_data did not return a tuple as expected")
