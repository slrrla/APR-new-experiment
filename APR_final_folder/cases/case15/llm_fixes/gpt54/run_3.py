from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, Z, StateFn
from qiskit.opflow.gradients import Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
params = list(ansatz.parameters)

# Build an expectation value expression
op = ~StateFn(Z) @ CircuitStateFn(ansatz)

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(op, params)
    print(f"{method} is ok")
