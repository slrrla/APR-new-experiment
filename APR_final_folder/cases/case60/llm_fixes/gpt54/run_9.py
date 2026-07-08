from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

# Build the circuit
qc = QuantumCircuit(3)
qc.cx(0, 2)

# Linear connectivity: 0 - 1 - 2
coupling_map = CouplingMap([[0, 1], [1, 2]])

# Transpile for the target connectivity
tqc = transpile(qc, coupling_map=coupling_map)

print("Transpiled circuit:")
print(tqc)

# Layout information may vary by Qiskit version / pass pipeline
layout = getattr(tqc, "layout", None)
print("Has layout:", layout is not None)

if layout is not None:
    final_layout = getattr(layout, "final_layout", None)
    print("final_layout is None:", final_layout is None)
else:
    print("No layout object attached to transpiled circuit.")


from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

qc = QuantumCircuit(3)
qc.cx(0, 2)

coupling_map = CouplingMap([[0, 1], [1, 2]])
tqc = transpile(qc, coupling_map=coupling_map, basis_gates=["cx", "u"])

print(tqc)
print("Operations:", tqc.count_ops())