from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

c1 = QuantumCircuit(3)
c1.cx(0, 2)

coupling_map = CouplingMap([[0, 1], [1, 2]])

c2 = transpile(
    c1,
    coupling_map=coupling_map,
    layout_method="trivial",
    routing_method="sabre"
)

print(c2.layout.final_layout is None)
print(c2)
