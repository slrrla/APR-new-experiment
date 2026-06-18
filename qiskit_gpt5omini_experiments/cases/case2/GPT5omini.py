from qiskit_machine_learning.datasets import ad_hoc_data

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10
random_seed = 10598

sample_total, training_input, test_input, class_labels = ad_hoc_data(
    training_size=training_dataset_size,
    test_size=testing_dataset_size,
    gap=0.3,
    n=feature_dim,
    seed=random_seed,
    include_sample_total=True,  # this flag may be required in newer versions
    plot_data=True
)
