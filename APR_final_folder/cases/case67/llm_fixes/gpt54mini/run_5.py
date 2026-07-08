from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

qreg = QuantumRegister(4)
creg = ClassicalRegister(4)

unitary = QuantumCircuit(qreg)
unitary.iswap(qreg[3], qreg[1])
unitary.h(qreg[1])

qc = QuantumCircuit(qreg, creg)
qc.compose(unitary, inplace=True)
qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")
compiled_circuit = transpile(qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)
