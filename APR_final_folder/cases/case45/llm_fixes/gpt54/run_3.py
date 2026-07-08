from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, PauliSumOp, StateFn
from qiskit.opflow.gradients import Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
observable = PauliSumOp.from_list([("Z", 1.0)])
expr = StateFn(observable, is_measurement=True) @ CircuitStateFn(ansatz)

params = list(ansatz.parameters)
values = {params[0]: 0.1, params[1]: 0.2}

for method in ["param_shift", "fin_diff", "lin_comb"]:
    grad_expr = Gradient(method).convert(expr)
    grad_val = grad_expr.assign_parameters(values).eval()
    print(method, grad_val)
