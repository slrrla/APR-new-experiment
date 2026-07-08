from qiskit_machine_learning.datasets import ad_hoc_data

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10
random_seed = 10598

# pass the dimension positionally to avoid a keyword mismatch
result = ad_hoc_data(training_dataset_size,
                     testing_dataset_size,
                     feature_dim,
                     gap=0.3,
                     plot_data=True,
                     seed=random_seed)

# Confirm what was returned and unpack correctly:
# many versions return (sample_total, training_input, test_input, class_labels)
# others return (training_input, test_input, class_labels, sample_total).
# Inspect and unpack based on the returned tuple length/order:
if isinstance(result, tuple) and len(result) == 4:
    # Example unpack assuming the common pattern (sample_total, training_input, test_input, class_labels)
    sample_total, training_input, test_input, class_labels = result
else:
    raise RuntimeError("Unexpected ad_hoc_data return format: inspect help(ad_hoc_data)")
