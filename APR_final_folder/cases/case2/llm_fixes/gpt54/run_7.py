sample_Total, training_input, test_input, class_labels


from qiskit_machine_learning.datasets import ad_hoc_data

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10

# For current qiskit-machine-learning versions, ad_hoc_data returns
# training features, training labels, test features, test labels.
# Disable plotting unless explicitly needed in notebook environments.
train_features, train_labels, test_features, test_labels = ad_hoc_data(
    training_size=training_dataset_size,
    test_size=testing_dataset_size,
    n=feature_dim,
    gap=0.3,
    plot_data=False,
)

print("Train features shape:", train_features.shape)
print("Train labels shape:", train_labels.shape)
print("Test features shape:", test_features.shape)
print("Test labels shape:", test_labels.shape)


from qiskit_machine_learning.datasets import ad_hoc_data

feature_dim = 2
training_dataset_size = 20
testing_dataset_size = 10

result = ad_hoc_data(
    training_size=training_dataset_size,
    test_size=testing_dataset_size,
    n=feature_dim,
    gap=0.3,
    plot_data=False,
)

if isinstance(result, tuple) and len(result) == 4:
    train_features, train_labels, test_features, test_labels = result
else:
    raise TypeError(
        f"Unexpected return type/shape from ad_hoc_data: {type(result)}"
    )

print("Train features shape:", train_features.shape)
print("Train labels shape:", train_labels.shape)
print("Test features shape:", test_features.shape)
print("Test labels shape:", test_labels.shape)


  sample_Total, training_input, test_input, class_labels