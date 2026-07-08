
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
# modern imports (if your version has gates elsewhere, see notes below)
from qiskit.circuit.library import CXGate, HGate

# build a circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# get Operator for the full circuit
op_from_circuit = Operator(qc)

# OR get operator for individual gates
op_h = Operator(HGate())
op_cx = Operator(CXGate())

# matrix data available as op.data
print(op_from_circuit.data.shape)
print(op_cx.data)  # CNOT matrix
