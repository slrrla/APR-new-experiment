
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile, Aer

# build circuit
qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

qc.iswap(3, 1)
qc.h(1)

# measure all qubits (simpler single call)
qc.measure(qreg, creg)

# get simulator backend (canonical import)
simulator = Aer.get_backend("aer_simulator")

# transpile for the simulator backend
compiled_circuit = transpile(qc, backend=simulator)

# run and get counts
job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)
