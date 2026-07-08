
from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

# create circuit
c1 = QuantumCircuit(3)
c1.cx(0, 2)

# define coupling map
coupling_map = CouplingMap([[0, 1], [1, 2]])

# transpile while ensuring layout selection is executed (optimization_level >= 1)
c2 = transpile(c1, coupling_map=coupling_map, optimization_level=1)

# final_layout availability depends on Terra version; this shows whether it was set
print(c2.layout.final_layout is not None)
