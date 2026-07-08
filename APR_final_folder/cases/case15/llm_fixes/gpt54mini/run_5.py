from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import (
    ParamShiftGradient,
    FiniteDiffGradient,
    LinCombGradient,
)

ansatz = RealAmplitudes(num_qubits=1, reps=1)
expr = CircuitStateFn(ansatz)

for grad_cls, method in [
    (ParamShiftGradient, "param_shift"),
    (FiniteDiffGradient, "fin_diff"),
    (LinCombGradient, "lin_comb"),
]:
    grad = grad_cls().convert(expr)
    print(f"{method} is ok")
