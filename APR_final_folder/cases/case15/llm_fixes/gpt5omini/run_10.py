
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, StateFn, Z
from qiskit.opflow.gradients import Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
observable = StateFn(Z)                      # measurement operator
expectation = observable @ CircuitStateFn(ansatz)  # expectation value <psi|Z|psi>

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(expectation)
    print(f"{method} is ok")
