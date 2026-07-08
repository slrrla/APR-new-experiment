from qiskit import QuantumCircuit
from qiskit.circuit import Delay
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(1)
qc.x(0)
qc.delay(1, 0)   # duration is backend-dependent and only meaningful in timed circuits
qc.rx(3.1416, 0)

state = Statevector.from_instruction(qc)
print(state.data.round(3))
