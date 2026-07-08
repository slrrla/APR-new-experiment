from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
import numpy as np

qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

# Apply controlled-RX between qubits 2 and 0
qc.crx(np.pi / 2, qreg[2], qreg[0])

# Repeat CX three times using a standard Python loop
for _ in range(3):
    qc.cx(qreg[2], qreg[0])

# Measure all qubits
qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")

# Transpile for the simulator backend
compiled_circuit = transpile(qc, backend=simulator)

# Run the simulation
job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()

print(result)