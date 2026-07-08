
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, StateFn, Z
from qiskit.opflow.gradients import Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
# build an expectation value: <Z> with respect to the ansatz state
expectation = StateFn(Z) @ CircuitStateFn(ansatz)

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(expectation)
    print(f"{method} is ok")
