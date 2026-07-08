from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

qc.draw('mpl')

# no issues with the below line
qi_operator_h = Operator.from_label('H')

# Create the CNOT gate and get its matrix
cnot_gate = Operator(qc.to_gate('cx', [0, 1]).to_matrix())

# Now, use the cnot_gate
print(cnot_gate)