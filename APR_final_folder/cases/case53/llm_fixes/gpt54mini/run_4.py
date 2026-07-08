from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.opflow import I, X, Y, Z
from qiskit.synthesis import SuzukiTrotter

# evolution time and operator we evolve
time = Parameter("t")
op = (I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I)

# use a supported synthesis method for Pauli evolution
synth = SuzukiTrotter(reps=1)
evo = PauliEvolutionGate(op, time=time, synthesis=synth)

# plug into circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
print(circuit.draw())

# bind time to some value
value = 0.23
bound = circuit.bind_parameters({time: value})

print(bound.decompose())
