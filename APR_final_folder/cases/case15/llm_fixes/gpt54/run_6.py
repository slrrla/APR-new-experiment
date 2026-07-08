from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, StateFn, PauliSumOp
from qiskit.opflow.gradients import Gradient

# Parameterized ansatz
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Define an observable so the gradient is taken for an expectation value
observable = PauliSumOp.from_list([("Z", 1.0)])

# Build <Z> expectation expression
expr = ~StateFn(observable) @ CircuitStateFn(ansatz)

for method in ["param_shift", "fin_diff", "lin_comb"]:
    grad = Gradient(method=method).convert(expr)
    print(f"{method} is ok: {grad}")