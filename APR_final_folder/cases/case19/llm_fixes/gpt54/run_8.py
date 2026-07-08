from qiskit import QuantumCircuit
from qiskit.circuit.library import HGate, CXGate
import qiskit.quantum_info as qi

# Build a simple Bell-state circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Optional drawing
# qc.draw('mpl')

# Valid: tensor-product label operator
op_hi = qi.Operator.from_label('HI')
print("Operator from label 'HI':")
print(op_hi)

# Correct way to get the CNOT operator
op_cx = qi.Operator(CXGate())
print("\nOperator for CX gate:")
print(op_cx)

# Alternative: from a circuit
cx_circ = QuantumCircuit(2)
cx_circ.cx(0, 1)
op_cx_from_circuit = qi.Operator(cx_circ)
print("\nOperator for CX from circuit:")
print(op_cx_from_circuit)


  from qiskit.circuit.library import HGate, CXGate