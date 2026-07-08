
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, StateFn, PauliSumOp, Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)

# create an observable (Z on the single qubit)
observable = PauliSumOp.from_list([("Z", 1.0)])

# build the scalar expectation: <ansatz| Z |ansatz>
expectation = StateFn(observable, is_measurement=True) @ CircuitStateFn(ansatz)

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(expectation)
    print(f"{method} is ok")
