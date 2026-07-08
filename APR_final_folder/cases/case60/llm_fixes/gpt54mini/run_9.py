from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

# Build the circuit
c1 = QuantumCircuit(3)
c1.cx(0, 2)

# Linear hardware connectivity: 0 -- 1 -- 2
coupling_map = CouplingMap([[0, 1], [1, 2]])

# Transpile with the coupling map
c2 = transpile(c1, coupling_map=coupling_map, optimization_level=0)

print(c2.layout.final_layout is None)  # Expected: False
print(c2)