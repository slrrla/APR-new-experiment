from qiskit import *
from qiskit.extensions import HGate, CXGate
import qiskit.quantum_info as qi

# Create a quantum circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Draw the circuit
qc.draw('mpl')

# No issues with the below line
qi.Operator.from_label('HI')

# Corrected line to create a CX operator
cx_operator = CXGate().to_matrix()

# Alternatively, use QuantumCircuit to create a CX operator
cx_circuit = QuantumCircuit(2)
cx_circuit.cx(0, 1)
cx_operator_from_circuit = qi.Operator(cx_circuit)

print(cx_operator)
print(cx_operator_from_circuit)