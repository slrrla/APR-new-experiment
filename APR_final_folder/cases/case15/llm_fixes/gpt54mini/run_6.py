from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import (
    ParamShiftGradient,
    FiniteDiffGradient,
    LinCombGradient,
)

ansatz = RealAmplitudes(num_qubits=1, reps=1)
state = CircuitStateFn(ansatz)

for method, grad_cls in [
    ("param_shift", ParamShiftGradient),
    ("fin_diff", FiniteDiffGradient),
    ("lin_comb", LinCombGradient),
]:
    grad = grad_cls().convert(state)
    print(f"{method} is ok")