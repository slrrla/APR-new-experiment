from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.quantum_info import SparsePauliOp
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import SuzukiTrotter

time = 11.0
t = Parameter("t")

# Hamiltonian: X⊗X⊗X + Z⊗Z⊗Z
H = SparsePauliOp.from_list([
    ("XXX", 1.0),
    ("ZZZ", 1.0),
])

synth = SuzukiTrotter(reps=1, order=1)

# Parameterized evolution
evo_gate = PauliEvolutionGate(H, time=t, synthesis=synth)
qc = QuantumCircuit(3)
qc.append(evo_gate, [0, 1, 2])

# Bind parameter
qc_bound = qc.assign_parameters({t: time})

print(qc)
print(qc_bound)
