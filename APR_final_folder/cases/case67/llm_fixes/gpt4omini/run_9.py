from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler.passes import *
from qiskit.transpiler import PassManager

# Define quantum and classical registers
qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

# Apply gates to the circuit
qc.h(1)  # Applying Hadamard gate to qubit 1
qc.iswap(qreg[3], qreg[1])  # Apply iSWAP gate between qubits 3 and 1

# Measure the qubits after all gates have been applied
qc.measure(qreg, creg)

# Set up the simulator backend
simulator = Aer.get_backend("aer_simulator")

# Use PassManager to apply optimizations
p = PassManager([CollectCliffords(), CommutativeInverseCancellation()])
qc = p.run(qc)

# Compile the circuit for the simulator
compiled_circuit = transpile(qc, backend=simulator)

# Execute the circuit on the simulator
job = simulator.run(compiled_circuit, shots=500)

# Get and print the results
result = job.result().get_counts()
print(result)