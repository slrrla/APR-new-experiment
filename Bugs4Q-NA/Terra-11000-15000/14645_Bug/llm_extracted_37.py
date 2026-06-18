from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler.passes import *
from qiskit.transpiler import PassManager

# Create quantum and classical registers
qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

# Apply iswap gate between qubits 3 and 1
qc.iswap(qreg[3], qreg[1])  # Change to qubit objects

# Apply Hadamard gate to qubit 1
qc.h(qreg[1])  # Change to qubit object

# Measure the qubits
for i in range(4):
    qc.measure(qreg[i], creg[i])  # Simplified using a loop

# Set the simulator backend
simulator = Aer.get_backend("aer_simulator")

# Create a PassManager and run it on the circuit
p = PassManager([CollectCliffords(), CommutativeInverseCancellation()])
qc = p.run(qc)

# Compile the quantum circuit
compiled_circuit = transpile(qc, backend=simulator)

# Execute the circuit on the simulator
job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)