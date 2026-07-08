from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

qc.iswap(3, 1)
qc.h(1)

# Measuring after all operations
qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")

# Transpile the circuit for the simulator backend
compiled_circuit = transpile(qc, backend=simulator)

# Execute the compiled circuit
job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)