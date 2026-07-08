from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

# Unitary part
qc.iswap(qreg[3], qreg[1])
qc.h(qreg[1])

# Measurements
qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")

# Let transpile handle optimization safely
compiled_circuit = transpile(qc, backend=simulator, optimization_level=1)

job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler.passes import CollectCliffords
from qiskit.transpiler import PassManager

qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")

# Build unitary circuit first
unitary_qc = QuantumCircuit(qreg)
unitary_qc.iswap(qreg[3], qreg[1])
unitary_qc.h(qreg[1])

# Apply Clifford collection only to the unitary part
pm = PassManager([CollectCliffords()])
optimized_unitary = pm.run(unitary_qc)

# Create final circuit with measurements
qc = QuantumCircuit(qreg, creg)
qc.compose(optimized_unitary, inplace=True)
qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")
compiled_circuit = transpile(qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)