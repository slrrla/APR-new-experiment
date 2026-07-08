from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

qc.iswap(3, 1)  # Apply the ISWAP gate between qubits 3 and 1
qc.h(1)         # Apply a Hadamard gate on qubit 1

# Measure qubits after operations
qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")

# Transpile the circuit for the simulator
compiled_circuit = transpile(qc, backend=simulator)

# Run the simulation with 500 shots
job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)