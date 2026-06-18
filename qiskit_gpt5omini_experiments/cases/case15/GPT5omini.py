from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, StateFn, PauliZ
from qiskit.opflow.gradients import Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
state = CircuitStateFn(ansatz)

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method)
    if method in ('param_shift', 'fin_diff'):
        # wrap the state into an expectation value of an observable (Z here)
        op = StateFn(PauliZ()) @ state
    else:
        # lin_comb can accept the raw state/circuit
        op = state
    grad_op = grad.convert(op)
    print(f"{method} is ok")
