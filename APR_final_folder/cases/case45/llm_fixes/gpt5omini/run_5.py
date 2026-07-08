
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, PauliZ
from qiskit.opflow.gradients import Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
state = CircuitStateFn(ansatz)
# build a scalar-valued expectation (e.g. <psi|Z|psi>)
expectation = (~state) @ PauliZ() @ state

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad_op = Gradient(method).convert(expectation)
    print(f"{method} is ok")
