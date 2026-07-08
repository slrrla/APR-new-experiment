from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

c1 = QuantumCircuit(3)
c1.cx(0, 2)

coupling_map = CouplingMap([[0, 1], [1, 2]])
c2 = transpile(c1, coupling_map=coupling_map)

layout = getattr(c2, "layout", None)
final_layout = getattr(layout, "final_layout", None) if layout is not None else None

print("layout:", layout)
print("final_layout:", final_layout)
print(c2)
