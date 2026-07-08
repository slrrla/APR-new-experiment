
from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

c1 = QuantumCircuit(3)
c1.cx(0, 2)  # use cx (controlled-X)

coupling_map = CouplingMap([[0, 1], [1, 2]])

# Ask the transpiler to perform routing (e.g. sabre). seed_transpiler makes the result deterministic.
c2 = transpile(c1, coupling_map=coupling_map, routing_method='sabre', seed_transpiler=123)

print(c2.layout.final_layout is None)  # expected: False (final_layout set by the layout/routing pass)
