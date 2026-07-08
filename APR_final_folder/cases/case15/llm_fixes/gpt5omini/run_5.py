
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)

for method in ['param_shift', 'finite_diff', 'lin_comb']:
    # explicitly provide the parameter list to be robust
    grad = Gradient(method).convert(CircuitStateFn(ansatz), params=list(ansatz.parameters))
    print(f"{method} is ok")
