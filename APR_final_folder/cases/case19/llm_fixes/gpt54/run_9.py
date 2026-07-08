from qiskit import QuantumCircuit
from qiskit.circuit.library import HGate, CXGate
import qiskit.quantum_info as qi

# Build a simple Bell-state circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Optional drawing
# qc.draw('mpl')

# Valid: tensor-product label of supported single-qubit operators
op_hi = qi.Operator.from_label('HI')
print("Operator from label 'HI':")
print(op_hi)

# Invalid: qi.Operator.from_label('CX')
# Correct ways to create the CX operator:

# Option 1: from the gate object
op_cx = qi.Operator(CXGate())
print("\nOperator for CX gate:")
print(op_cx)

# Option 2: from a circuit containing CX
cx_circ = QuantumCircuit(2)
cx_circ.cx(0, 1)
op_cx_from_circuit = qi.Operator(cx_circ)
print("\nOperator for CX from circuit:")
print(op_cx_from_circuit)

# Option 3: explicit matrix if needed
# import numpy as np
# cx_matrix = np.array([
#     [1, 0, 0, 0],
#     [0, 1, 0, 0],
#     [0, 0, 0, 1],
#     [0, 0, 1, 0]
# ], dtype=complex)
# op_cx_matrix = qi.Operator(cx_matrix)