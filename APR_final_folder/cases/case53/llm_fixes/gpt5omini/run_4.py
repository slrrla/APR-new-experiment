
from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import SuzukiTrotter
from qiskit.opflow import I, X, Y, Z

time = Parameter("t")
op = (I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I)

synth = SuzukiTrotter()              # supports symbolic t
evo = PauliEvolutionGate(op, time=time, synthesis=synth)

circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))

bound = circuit.bind_parameters({time: 0.23})
print(bound.decompose())
