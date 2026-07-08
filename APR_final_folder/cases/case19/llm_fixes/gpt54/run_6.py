from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate
import qiskit.quantum_info as qi

# Build a Bell-state circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Optional drawing
# qc.draw('mpl')

# Valid: tensor product of single-qubit labels
op_hi = qi.Operator.from_label('HI')
print("Operator from label 'HI':")
print(op_hi)

# Correct way to get the CX operator: from the gate object
op_cx = qi.Operator(CXGate())
print("\nOperator for CX gate:")
print(op_cx)

# Alternative: from a circuit containing only CX
cx_circuit = QuantumCircuit(2)
cx_circuit.cx(0, 1)
op_cx_from_circuit = qi.Operator(cx_circuit)
print("\nOperator for CX from circuit:")
print(op_cx_from_circuit)