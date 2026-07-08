
from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

# create circuit
c1 = QuantumCircuit(3)
c1.cx(0, 2)  # use 'cx' (alias cnot also exists in some versions)

# define coupling map
coupling_map = CouplingMap([[0, 1], [1, 2]])

# request layout/routing explicitly so the transpiler computes a mapping
c2 = transpile(
    c1,
    coupling_map=coupling_map,
    layout_method='dense',        # force layout search
    routing_method='sabre',       # perform routing and possible swaps
    optimization_level=3,
    seed_transpiler=42
)

# now final_layout should be set (or at least populated more consistently)
print(c2.layout.final_layout is not None)
