
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, PauliZ
from qiskit.opflow.gradients import Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
state = CircuitStateFn(ansatz)

# make a scalar expectation value: <0|U† Z U |0>
expectation = (~state) @ PauliZ(0) @ state

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad_op = Gradient(method).convert(expectation)
    print(f"{method} is ok — produced gradient operator of type {type(grad_op)}")
