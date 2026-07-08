from qiskit import QuantumCircuit
import qiskit.quantum_info as qi

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

qc.draw('mpl')

# valid
qi.Operator.from_label('HI')

# corrected ways to represent CX
op1 = qi.Operator(qc)          # operator from the circuit
op2 = qi.Operator.from_label('XI')  # not CX; this is just an example of valid label usage
