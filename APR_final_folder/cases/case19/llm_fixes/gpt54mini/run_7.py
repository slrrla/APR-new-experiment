from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate
import qiskit.quantum_info as qi

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Draw circuit
qc.draw('mpl')

# Valid: tensor-product label of single-qubit operators
op_hi = qi.Operator.from_label('HI')

# Correct way to get the CNOT operator
op_cx = qi.Operator(CXGate())

# Alternatively, derive the operator directly from a circuit
cx_circuit = QuantumCircuit(2)
cx_circuit.cx(0, 1)
op_cx_from_circuit = qi.Operator(cx_circuit)

print(op_hi.data)
print(op_cx.data)
print(op_cx_from_circuit.data)