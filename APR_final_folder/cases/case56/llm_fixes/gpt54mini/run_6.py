from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.quantum_info import SparsePauliOp
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import SuzukiTrotter

time = 11.0
t = Parameter("t")

# H = X⊗X⊗X + Z⊗Z⊗Z
# Qiskit Pauli labels are ordered right-to-left with respect to qubit indices.
H = SparsePauliOp.from_list([
    ("XXX", 1.0),
    ("ZZZ", 1.0),
])

# Numeric time evolution
evo_num = PauliEvolutionGate(H, time=time, synthesis=SuzukiTrotter(reps=1, order=1))
qc_num = QuantumCircuit(3)
qc_num.append(evo_num, [0, 1, 2])
print(qc_num)

# Parameterized time evolution
evo_param = PauliEvolutionGate(H, time=t, synthesis=SuzukiTrotter(reps=1, order=1))
qc_param = QuantumCircuit(3)
qc_param.append(evo_param, [0, 1, 2])

# Bind the parameter on the circuit
qc_bound = qc_param.assign_parameters({t: time})
print(qc_bound)