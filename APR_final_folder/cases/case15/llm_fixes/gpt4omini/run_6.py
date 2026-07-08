from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import Gradient
from qiskit.quantum_info import Statevector

ansatz = RealAmplitudes(num_qubits=1, reps=1)
state_fn = CircuitStateFn(ansatz)

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(state_fn)
    print(f"{method} is ok")