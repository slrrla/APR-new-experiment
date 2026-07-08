print(c2.layout.final_layout is None)  # True


from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

# Original circuit
c1 = QuantumCircuit(3)
c1.cx(0, 2)

# Linear connectivity: 0 - 1 - 2
coupling_map = CouplingMap([[0, 1], [1, 2]])

# Transpile for the coupling constraints
c2 = transpile(c1, coupling_map=coupling_map)

print("Original circuit:")
print(c1)
print("\nTranspiled circuit:")
print(c2)

# Do not assume final_layout is populated.
# Use getattr for compatibility across versions.
layout = getattr(c2, "layout", None)
final_layout = getattr(layout, "final_layout", None) if layout is not None else None

print("\nfinal_layout:", final_layout)
print("final_layout is None:", final_layout is None)