qc.iswap(3, 1)
qc.h(1)


qc.iswap(qreg[3], qreg[1])
qc.h(qreg[1])


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

# Create registers and circuit
qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

# Use explicit qubit objects from the register
qc.iswap(qreg[3], qreg[1])
qc.h(qreg[1])

# Measure all qubits
qc.measure(qreg[0], creg[0])
qc.measure(qreg[1], creg[1])
qc.measure(qreg[2], creg[2])
qc.measure(qreg[3], creg[3])

# Simulator backend
simulator = Aer.get_backend("aer_simulator")

# Transpile directly for the backend
compiled_circuit = transpile(qc, backend=simulator)

# Run
job = simulator.run(compiled_circuit, shots=500)
result = job.result()
counts = result.get_counts()

print(counts)


- If you want a simpler measurement API, you can replace the individual measurements with: