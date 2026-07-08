Gradient(method)


from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import ParamShift, FiniteDiff, LinComb

ansatz = RealAmplitudes(num_qubits=1, reps=1)

gradient_methods = {
    "param_shift": ParamShift(),
    "fin_diff": FiniteDiff(),
    "lin_comb": LinComb(),
}

for name, grad_obj in gradient_methods.items():
    grad = grad_obj.convert(CircuitStateFn(ansatz))
    print(f"{name} is ok")