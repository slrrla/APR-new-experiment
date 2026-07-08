from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

# Build a circuit using the current Qiskit API
c1 = QuantumCircuit(3)
c1.cx(0, 2)

# Linear device connectivity: 0 -- 1 -- 2
coupling_map = CouplingMap([[0, 1], [1, 2]])

# Transpile with an explicit optimization level and routing/layout behavior
c2 = transpile(
    c1,
    coupling_map=coupling_map,
    optimization_level=0,
    layout_method="trivial",
    routing_method="sabre",
)

print(c2)
print("final_layout:", c2.layout.final_layout if c2.layout is not None else None)