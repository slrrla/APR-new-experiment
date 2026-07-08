from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

qc = QuantumCircuit(3)
qc.cx(0, 2)

coupling_map = CouplingMap([[0, 1], [1, 2]])
tqc = transpile(qc, coupling_map=coupling_map)

layout = getattr(tqc, "layout", None)
if layout is not None:
    print(layout)
else:
    print("No layout metadata available")
