from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, PauliSumOp, StateFn
from qiskit.opflow.gradients import Gradient

# Parameterized ansatz
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Build a valid expectation expression: <psi(theta)| Z |psi(theta)>
observable = PauliSumOp.from_list([("Z", 1.0)])
psi = CircuitStateFn(ansatz)
expectation = StateFn(observable, is_measurement=True) @ psi

# Use only methods supported by the installed opflow version.
# 'param_shift' is commonly supported in opflow.
supported_methods = ["param_shift"]

for method in supported_methods:
    grad = Gradient(method=method).convert(expectation)
    print(f"{method} is ok: {grad}")