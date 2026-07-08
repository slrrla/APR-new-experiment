
from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

c1 = QuantumCircuit(3)
c1.cx(0, 2)                                 # use canonical cx
coupling_map = CouplingMap([[0, 1], [1, 2]])
# request the routing pass explicitly so a final_layout is produced
c2 = transpile(c1, coupling_map=coupling_map, routing_method='sabre', optimization_level=1)
print(c2.layout.final_layout is None)      # should be False when a non-trivial layout was chosen
