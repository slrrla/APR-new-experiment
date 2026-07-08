from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import CollectCliffords, CommutativeInverseCancellation

# Registers
qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")

# Build unitary portion first
qc_unitary = QuantumCircuit(qreg, creg)
qc_unitary.iswap(qreg[3], qreg[1])
qc_unitary.h(qreg[1])

# Run optimization passes only on the unitary circuit
pm = PassManager([
    CollectCliffords(),
    CommutativeInverseCancellation(),
])
qc_optimized = pm.run(qc_unitary)

# Add measurements after optimization
qc_optimized.measure(qreg, creg)

# Backend
simulator = Aer.get_backend("aer_simulator")

# Transpile for backend
compiled_circuit = transpile(qc_optimized, backend=simulator)

# Execute
job = simulator.run(compiled_circuit, shots=500)
result = job.result()
counts = result.get_counts()

print(counts)