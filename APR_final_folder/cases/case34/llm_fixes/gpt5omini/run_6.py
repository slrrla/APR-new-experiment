
from qiskit import QuantumCircuit
from qiskit.visualization import plot_state_qsphere
from qiskit.quantum_info import Statevector

# initial state |01>
sv = Statevector.from_label('01')

# build circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# evolve the state by the circuit
new_sv = sv.evolve(qc)            # returns a Statevector in current qiskit

# plot using the Statevector (do NOT use .data)
plot_state_qsphere(new_sv)

# Robust alternative if evolve returned a raw array in older versions:
# raw = sv.evolve(qc)
# new_sv = Statevector(raw)      # ensure a Statevector object
# plot_state_qsphere(new_sv)
