
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import StateFn
from qiskit.opflow.gradients import Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
state_fn = StateFn(ansatz)            # wrap the circuit as a StateFn operator

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(state_fn)
    print(f"{method} is ok")
