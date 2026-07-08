from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

# Build small circuits for the operations
h_circ = QuantumCircuit(2)
h_circ.h(0)

cx_circ = QuantumCircuit(2)
cx_circ.cx(0, 1)

# Start from |00>
sv = Statevector.from_label('00')
sv_initial = sv.copy()
sv_after_h = sv.evolve(h_circ)           # state after Hadamard
sv_after_cx = sv_after_h.evolve(cx_circ) # state after CNOT

# statevectors are in sv_initial.data, sv_after_h.data, sv_after_cx.data
