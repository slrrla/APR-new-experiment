from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

# Original circuit
qc = QuantumCircuit(3)
qc.cx(0, 2)

# Linear connectivity: 0 -- 1 -- 2
coupling_map = CouplingMap([[0, 1], [1, 2]])

# Transpile for the target connectivity
tqc = transpile(qc, coupling_map=coupling_map, optimization_level=0)

print("Original circuit:")
print(qc)

print("\nTranspiled circuit:")
print(tqc)

# Safely inspect layout information if present
layout = getattr(tqc, "layout", None)
print("\nLayout object:", layout)

if layout is not None:
    final_layout = getattr(layout, "final_layout", None)
    print("Final layout:", final_layout)
else:
    print("No layout attribute attached to transpiled circuit.")

# Optional: verify all CX gates follow the coupling map
allowed_edges = {tuple(edge) for edge in coupling_map.get_edges()}
allowed_edges |= {(b, a) for (a, b) in allowed_edges}  # allow reverse direction if basis permits

for instr, qargs, _ in tqc.data:
    if instr.name == "cx":
        q0 = tqc.find_bit(qargs[0]).index
        q1 = tqc.find_bit(qargs[1]).index
        if (q0, q1) not in allowed_edges:
            raise ValueError(f"Invalid CX on edge ({q0}, {q1}) for coupling map")

print("\nTranspilation completed successfully.")