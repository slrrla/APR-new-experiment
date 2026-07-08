from qiskit import QuantumCircuit
import qiskit.quantum_info as qi

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

qc.draw('mpl')

# valid
qi.Operator.from_label('HI')

# correct way to get the operator for CX
cx_op = qi.Operator(QuantumCircuit(2).cx(0, 1))
print(cx_op)
