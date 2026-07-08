from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

# Build circuit
qc = QuantumCircuit(1)
qc.x(0)

# Use delay instead of deprecated wait
qc.delay(1, 0, unit="dt")

qc.rx(3.1416, 0)

# Get final statevector directly
state = Statevector.from_instruction(qc)
print(state)


from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

qc = QuantumCircuit(1)
qc.x(0)
qc.delay(1, 0, unit="dt")
qc.rx(3.1416, 0)

backend = AerSimulator(method="statevector")
tqc = transpile(qc, backend)
result = backend.run(tqc).result()
state = result.get_statevector(tqc)
print(state)