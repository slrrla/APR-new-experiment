
from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

c1 = QuantumCircuit(3)
c1.cx(0, 2)  # use canonical 'cx' (alias 'cnot' also exists)
coupling_map = CouplingMap([[0, 1], [1, 2]])

# Ensure a layout pass runs by specifying a layout_method (or provide a backend)
c2 = transpile(c1, coupling_map=coupling_map, layout_method='trivial', routing_method='basic')

# Now final_layout should be set (not None)
print(c2.layout.final_layout is None)  # expected: False
