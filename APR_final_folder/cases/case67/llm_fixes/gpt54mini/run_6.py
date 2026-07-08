from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

# Create registers and circuit
qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

# Gates
qc.iswap(3, 1)
qc.h(1)

# Measurements
qc.measure(qreg[0], creg[0])
qc.measure(qreg[1], creg[1])
qc.measure(qreg[2], creg[2])
qc.measure(qreg[3], creg[3])

# Simulator
simulator = Aer.get_backend("aer_simulator")

# Transpile directly for the backend
compiled_circuit = transpile(qc, backend=simulator)

# Run
job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()

print(result)