circuit.bind_parameters({time: value})
  

from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import SuzukiTrotter
from qiskit.opflow import I, X, Y, Z

# Evolution time
time = Parameter("t")

# Hamiltonian / operator to evolve
op = (I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I)

# Use a synthesis method compatible with Pauli evolution
synth = SuzukiTrotter(reps=1)
evo = PauliEvolutionGate(op, time=time, synthesis=synth)

# Build circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
print(circuit.draw())

# Correct parameter binding: use a dict {Parameter: value}
value = 0.23
bound = circuit.bind_parameters({time: value})

print(bound.decompose())