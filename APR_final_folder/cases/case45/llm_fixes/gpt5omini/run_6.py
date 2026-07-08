
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, StateFn, Z
from qiskit.opflow.gradients import Gradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
# build an expectation <psi(theta)| Z |psi(theta)>
expectation = StateFn(Z, is_measurement=True) @ CircuitStateFn(ansatz)

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    # specify the parameters to differentiate with respect to
    grad = Gradient(method).convert(expectation, params=list(ansatz.parameters))
    print(f"{method} is ok")
