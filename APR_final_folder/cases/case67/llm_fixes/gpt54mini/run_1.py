from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler import PassManager

qreg = QuantumRegister(4)
creg = ClassicalRegister(4)

unitary_qc = QuantumCircuit(qreg)
unitary_qc.iswap(3, 1)
unitary_qc.h(1)

simulator = Aer.get_backend("aer_simulator")
optimized_unitary = transpile(unitary_qc, backend=simulator)

qc = QuantumCircuit(qreg, creg)
qc.compose(optimized_unitary, inplace=True)
qc.measure(qreg, creg)

job = simulator.run(transpile(qc, backend=simulator), shots=500)
result = job.result().get_counts()
print(result)
