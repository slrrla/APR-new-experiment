from qiskit import QuantumCircuit
import qiskit.quantum_info as qi

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

qc.draw('mpl')

# Construct operator from a circuit instead of a label
op = qi.Operator(qc)
print(op)
