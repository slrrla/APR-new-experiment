from qiskit_machine_learning.datasets import ad_hoc_data

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10

data = ad_hoc_data(
    training_size=training_dataset_size,
    test_size=testing_dataset_size,
    gap=0.3,
    n=feature_dim,
    plot_data=True,
)

print(type(data))
print(len(data) if hasattr(data, "__len__") else data)
