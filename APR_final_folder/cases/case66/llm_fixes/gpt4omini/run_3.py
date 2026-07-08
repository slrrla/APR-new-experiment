from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
import numpy as np

# Define quantum and classical registers
qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

# Apply a CRX gate
qc.crx(np.pi/2, 2, 0)

# Use a standard Python loop instead of for_loop
for i in range(3):
    qc.cx(2, 0)

# Measure the qubits
qc.measure(qreg[0], creg[0])
qc.measure(qreg[1], creg[1])
qc.measure(qreg[2], creg[2])
qc.measure(qreg[3], creg[3])

# Setup and run the simulator
simulator = Aer.get_backend("aer_simulator")
compiled_circuit = transpile(qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)