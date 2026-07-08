
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
params = list(ansatz.parameters)  # explicitly pass the parameters

for method in ['param_shift', 'finite_difference', 'lin_comb']:
    grad = Gradient(method)
    grad_op = grad.convert(CircuitStateFn(ansatz), params)
    print(f"{method} is ok")
