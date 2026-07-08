# robust_ad_hoc_data_load.py
import inspect

training_dataset_size = 20
testing_dataset_size = 10
feature_dim = 2
gap = 0.3
plot_data = True

# 1) import ad_hoc_data from whichever place it exists
try:
    # older layout or typical import
    from qiskit_machine_learning.datasets import ad_hoc_data
except Exception:
    # newer layout in some versions
    try:
        from qiskit_machine_learning.datasets.classification import ad_hoc_data
    except Exception as e:
        raise ImportError("Could not import ad_hoc_data from qiskit_machine_learning.datasets or .datasets.classification") from e

# 2) inspect signature and prepare kwargs to match whatever names exist
sig_params = list(inspect.signature(ad_hoc_data).parameters.keys())

kwargs = {}
# training size parameter (different releases may use different names)
if 'training_size' in sig_params:
    kwargs['training_size'] = training_dataset_size
elif 'training_dataset_size' in sig_params:
    kwargs['training_dataset_size'] = training_dataset_size

# test size
if 'test_size' in sig_params:
    kwargs['test_size'] = testing_dataset_size
elif 'test_dataset_size' in sig_params:
    kwargs['test_dataset_size'] = testing_dataset_size

# feature dimension / n
if 'n' in sig_params:
    kwargs['n'] = feature_dim
elif 'feature_dim' in sig_params:
    kwargs['feature_dim'] = feature_dim
elif 'num_qubits' in sig_params:
    kwargs['num_qubits'] = feature_dim

# gap and plot_data (commonly named)
if 'gap' in sig_params:
    kwargs['gap'] = gap
if 'plot_data' in sig_params:
    kwargs['plot_data'] = plot_data

# 3) call function
result = ad_hoc_data(**kwargs)

# 4) normalize outputs to expected variables
# older examples returned 4 values: (sample_Total, training_input, test_input, class_labels)
# some versions return 3: (training_input, test_input, class_labels)
sample_Total = None
training_input = None
test_input = None
class_labels = None

if isinstance(result, tuple):
    if len(result) == 4:
        sample_Total, training_input, test_input, class_labels = result
    elif len(result) == 3:
        training_input, test_input, class_labels = result
    else:
        # unexpected shape: just keep raw result
        sample_Total = result
else:
    # single return object (unlikely) — assign raw
    sample_Total = result

# now sample_Total, training_input, test_input, class_labels are set where available
print("Loaded dataset. training_input keys/type:", type(training_input))
