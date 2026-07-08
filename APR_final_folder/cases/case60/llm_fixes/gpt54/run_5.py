from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

c1 = QuantumCircuit(3)
c1.cx(0, 2)

coupling_map = CouplingMap([[0, 1], [1, 2]])
c2 = transpile(
    c1,
    coupling_map=coupling_map,
    basis_gates=["cx", "u"],
    optimization_level=0
)

print(c2)
print(c2.layout)
print(c2.layout.final_layout)
