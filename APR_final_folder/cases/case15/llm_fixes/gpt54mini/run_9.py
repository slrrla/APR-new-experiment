from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import ParamShift, FiniteDiff, LinComb

ansatz = RealAmplitudes(num_qubits=1, reps=1)
state_fn = CircuitStateFn(ansatz)

for grad_cls, method in [
    (ParamShift, "param_shift"),
    (FiniteDiff, "fin_diff"),
    (LinComb, "lin_comb"),
]:
    grad = grad_cls().convert(state_fn)
    print(f"{method} is ok")