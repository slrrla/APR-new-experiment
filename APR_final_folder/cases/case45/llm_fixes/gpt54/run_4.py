from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, PauliSumOp, StateFn
from qiskit.opflow.gradients import Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
params = list(ansatz.parameters)

observable = PauliSumOp.from_list([("Z", 1.0)])
expr = StateFn(observable, is_measurement=True) @ CircuitStateFn(ansatz)

for method in ["param_shift", "fin_diff", "lin_comb"]:
    grad = Gradient(method=method).convert(expr, params)
    print(f"{method} is ok")
