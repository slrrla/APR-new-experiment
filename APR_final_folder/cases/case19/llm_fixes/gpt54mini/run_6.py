qi.Operator.from_label('CX')


from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Draw the circuit
qc.draw('mpl')

# Correct way: convert the circuit to an Operator
op = Operator(qc)

print(op)


from qiskit.quantum_info import Operator
from qiskit.circuit.library import CXGate

cx_op = Operator(CXGate())
print(cx_op)


  from qiskit import QuantumCircuit
  from qiskit.quantum_info import Operator