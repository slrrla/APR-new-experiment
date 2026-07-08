sample_Total,training_input,test_input,class_labels = ad_hoc_data(...)


from qiskit_machine_learning.datasets import ad_hoc_data

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10

# Match the current return signature
training_input, test_input, class_labels = ad_hoc_data(
    training_size=training_dataset_size,
    test_size=testing_dataset_size,
    gap=0.3,
    n=feature_dim,
    plot_data=True,
)

print("Training input keys:", training_input.keys())
print("Test input keys:", test_input.keys())
print("Class labels:", class_labels)


from qiskit_machine_learning.datasets import ad_hoc_data

result = ad_hoc_data(
    training_size=20,
    test_size=10,
    gap=0.3,
    n=2,
    plot_data=True,
)

if len(result) == 4:
    sample_total, training_input, test_input, class_labels = result
else:
    training_input, test_input, class_labels = result
    sample_total = None