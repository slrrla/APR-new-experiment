~StateFn(H) @ CircuitStateFn(ansatz)


from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, PauliSumOp, StateFn
from qiskit.opflow.gradients import Gradient

# Parameterized ansatz
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Observable for an expectation value <psi(theta)| Z |psi(theta)>
observable = PauliSumOp.from_list([("Z", 1.0)])

# Build differentiable scalar expression
expr = ~StateFn(observable) @ CircuitStateFn(ansatz)

for method in ["param_shift", "fin_diff", "lin_comb"]:
    grad = Gradient(method).convert(expr)
    print(f"{method} is ok: {grad}")