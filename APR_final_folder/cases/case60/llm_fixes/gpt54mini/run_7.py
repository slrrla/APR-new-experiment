from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

# Build the circuit with the correct gate name
qc = QuantumCircuit(3)
qc.cx(0, 2)

# Linear connectivity: 0 -- 1 -- 2
coupling_map = CouplingMap([[0, 1], [1, 2]])

# Transpile for the given connectivity
tqc = transpile(qc, coupling_map=coupling_map, optimization_level=1)

print(tqc)
print("final_layout is None:", tqc.layout.final_layout is None)