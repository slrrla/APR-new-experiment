from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, Z, StateFn
from qiskit.opflow.gradients import Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
params = list(ansatz.parameters)

expr = StateFn(Z, is_measurement=True) @ CircuitStateFn(ansatz)

for method in ["param_shift", "fin_diff", "lin_comb"]:
    grad = Gradient(method=method).convert(expr, params)
    print(f"{method} is ok")
