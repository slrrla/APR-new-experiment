from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
import numpy as np

# Create quantum and classical registers
qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

# Apply CRX gate
qc.crx(np.pi / 2, 2, 0)

# Apply CX gates in a loop
for _ in range(3):
    qc.cx(2, 0)

# Measure qubits
qc.measure(qreg[0], creg[0])
qc.measure(qreg[1], creg[1])
qc.measure(qreg[2], creg[2])
qc.measure(qreg[3], creg[3])

# Set up the simulator
simulator = Aer.get_backend("aer_simulator")

# Transpile the circuit
compiled_circuit = transpile(qc, backend=simulator)

# Run the simulation
job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)