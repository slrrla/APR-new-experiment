from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
from qiskit.circuit.library import HGate, CXGate

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Draw circuit
qc.draw('mpl')

# Valid: tensor-product label for two qubits
op_hi = Operator.from_label('HI')

# Correct way to get the CNOT operator
op_cx = Operator(CXGate())
# or equivalently:
# op_cx = Operator(QuantumCircuit(2).cx(0, 1))