from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

# Build the circuit
c1 = QuantumCircuit(3)
c1.cx(0, 2)

# Define hardware connectivity
coupling_map = CouplingMap([[0, 1], [1, 2]])

# Transpile with explicit routing so a final layout is produced
c2 = transpile(
    c1,
    coupling_map=coupling_map,
    routing_method="sabre",
    optimization_level=1,
)

print(c2.layout.final_layout is None)  # Typically False when routing occurs
print(c2)