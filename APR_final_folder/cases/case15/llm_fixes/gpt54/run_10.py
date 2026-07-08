from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, StateFn, Z
from qiskit.opflow.gradients import Gradient

# Parameterized ansatz
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Define a scalar objective: <psi(theta)| Z |psi(theta)>
expr = StateFn(Z, is_measurement=True) @ CircuitStateFn(ansatz)

for method in ["param_shift", "fin_diff", "lin_comb"]:
    grad_expr = Gradient(method).convert(expr)
    print(f"{method} is ok: {grad_expr}")