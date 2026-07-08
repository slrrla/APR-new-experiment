
from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.i(0)          # use the current identity method
print(circuit)

# alternative using the gate class:
# from qiskit.circuit.library import IGate
# circuit.append(IGate(), [0])
