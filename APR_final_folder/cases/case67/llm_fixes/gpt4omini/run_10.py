from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

# Create quantum and classical registers
qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

# Apply ISWAP gate
qc.iswap(3, 1)

# Apply Hadamard gate
qc.h(1)

# Measure the qubits
qc.measure(qreg[0], creg[0])
qc.measure(qreg[1], creg[1])
qc.measure(qreg[2], creg[2])
qc.measure(qreg[3], creg[3])

# Get the simulator backend
simulator = Aer.get_backend("aer_simulator")

# Transpile the circuit - no need for additional pass manager here
compiled_circuit = transpile(qc, backend=simulator)

# Execute the circuit
job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)