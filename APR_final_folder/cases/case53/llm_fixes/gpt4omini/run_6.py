from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.quantum_info import Operator
from qiskit.opflow import I, X, Y, Z, PrimitiveOp

# evolution time and operator we evolve
time = Parameter("t")
op = PrimitiveOp((I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I))

# evolution gate
evo = PauliEvolutionGate(op, time=time)

# plug into circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
print(circuit.draw())

# bind time to some value and obtain matrix
value = 0.23
bound = circuit.bind_parameters({time: value})  # using a dictionary for binding

print(bound.decompose())