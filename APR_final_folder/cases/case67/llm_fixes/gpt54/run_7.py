from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

# Unitary operations
qc.iswap(qreg[3], qreg[1])
qc.h(qreg[1])

# Measurements
qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")

# Let transpile handle decomposition/optimization safely
compiled_circuit = transpile(qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler.passes import CollectCliffords, CommutativeInverseCancellation
from qiskit.transpiler import PassManager

qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")

# Build unitary-only circuit first
qc_unitary = QuantumCircuit(qreg)
qc_unitary.iswap(qreg[3], qreg[1])
qc_unitary.h(qreg[1])

# Apply passes only to unitary portion
pm = PassManager([
    CollectCliffords(),
    CommutativeInverseCancellation()
])
qc_unitary_optimized = pm.run(qc_unitary)

# Add measurements in a fresh circuit
qc = QuantumCircuit(qreg, creg)
qc.compose(qc_unitary_optimized, inplace=True)
qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")
compiled_circuit = transpile(qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)