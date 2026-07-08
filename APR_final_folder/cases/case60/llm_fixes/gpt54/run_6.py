c2.layout.final_layout is None


from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

# Build a circuit that is not directly compatible with the coupling map
c1 = QuantumCircuit(3)
c1.cx(0, 2)

coupling_map = CouplingMap([[0, 1], [1, 2]])

# Transpile for the given connectivity
c2 = transpile(c1, coupling_map=coupling_map, optimization_level=0)

print("Original circuit:")
print(c1)
print("\nTranspiled circuit:")
print(c2)

# Do not assume final_layout must be populated.
layout = getattr(c2, "layout", None)
final_layout = getattr(layout, "final_layout", None) if layout is not None else None
print("\nfinal_layout:", final_layout)

# A better check is whether the transpiled circuit now respects the coupling map
print("\nTranspiled operations:")
print(c2.count_ops())