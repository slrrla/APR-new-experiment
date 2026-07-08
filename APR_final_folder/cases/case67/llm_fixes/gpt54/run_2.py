from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

qc.iswap(qreg[3], qreg[1])
qc.h(qreg[1])

qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")
compiled_circuit = transpile(qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)
