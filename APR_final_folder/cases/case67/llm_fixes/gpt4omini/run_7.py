from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import Optimize1qGates
import numpy as np

# Create quantum and classical registers
qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

# Add operations to the circuit
qc.iswap(3, 1)
qc.h(1)

# Measure the qubits
qc.measure(qreg[0], creg[0])
qc.measure(qreg[1], creg[1])
qc.measure(qreg[2], creg[2])
qc.measure(qreg[3], creg[3])

# Choose the simulator backend
simulator = Aer.get_backend("aer_simulator")

# Use a PassManager to optimize the circuit with available passes
p = PassManager([Optimize1qGates()])
qc = p.run(qc)

# Transpile the circuit for the simulator
compiled_circuit = transpile(qc, backend=simulator)

# Run the simulation and get the results
job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)