from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

# Build the circuit using the modern CX gate
qc = QuantumCircuit(3)
qc.cx(0, 2)

# Linear connectivity: 0 -- 1 -- 2
coupling_map = CouplingMap([[0, 1], [1, 2]])

# Transpile with routing enabled by the coupling map
tqc = transpile(qc, coupling_map=coupling_map, optimization_level=0)

print(tqc.layout.final_layout is None)  # Typically False when routing occurs
print(tqc)