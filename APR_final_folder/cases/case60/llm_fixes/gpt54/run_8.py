from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

# Build circuit
qc = QuantumCircuit(3)
qc.cx(0, 2)

# Linear connectivity: 0 - 1 - 2
coupling_map = CouplingMap([[0, 1], [1, 2]])

# Transpile for the given connectivity
tqc = transpile(qc, coupling_map=coupling_map)

print("Original circuit:")
print(qc)

print("\nTranspiled circuit:")
print(tqc)

# final_layout may validly be None if no final permutation is needed
layout = getattr(tqc, "layout", None)
final_layout = getattr(layout, "final_layout", None) if layout is not None else None

print("\nfinal_layout:", final_layout)
print("final_layout is None:", final_layout is None)


from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

qc = QuantumCircuit(3)
qc.cx(0, 2)

coupling_map = CouplingMap([[0, 1], [1, 2]])

tqc = transpile(
    qc,
    coupling_map=coupling_map,
    basis_gates=["cx", "u"]
)

print(tqc)
print("layout:", tqc.layout)
print("final_layout:", getattr(tqc.layout, "final_layout", None))