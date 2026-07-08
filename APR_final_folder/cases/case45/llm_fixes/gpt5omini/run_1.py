
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
state = CircuitStateFn(ansatz)
params = list(ansatz.parameters)   # explicit parameter list

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad_op = Gradient(method).convert(state, params=params)
    print(f"{method} is ok")
