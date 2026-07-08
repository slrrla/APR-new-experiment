from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
from qiskit.transpiler import CouplingMap
from qiskit import transpile

# Create a quantum circuit with 3 qubits
c1 = QuantumCircuit(3)

# Use a sequence of gates to ensure proper coupling
c1.cnot(0, 1)  # CNOT between qubit 0 and 1
c1.cnot(1, 2)  # CNOT between qubit 1 and 2

# Define the coupling map
coupling_map = CouplingMap([[0, 1], [1, 2]])

# Transpile the circuit with the defined coupling map
c2 = transpile(c1, coupling_map=coupling_map)

# Check if the final layout is generated
print(c2.layout.final_layout is not None)  # Should now be False