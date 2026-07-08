with qc.for_loop(range(3)) as i:
    qc.cx(2, 0)


p = PassManager(CommutativeInverseCancellation())
qc = p.run(qc)


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler.passes import CommutativeInverseCancellation
from qiskit.transpiler import PassManager
import numpy as np

# Registers
qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

# Gate sequence
qc.crx(np.pi / 2, qreg[2], qreg[0])

# Replace control-flow loop with explicit repeated gates
for _ in range(3):
    qc.cx(qreg[2], qreg[0])

# Measure all qubits into matching classical bits
qc.measure(qreg, creg)

# Simulator
simulator = Aer.get_backend("aer_simulator")

# Optional pass manager
pm = PassManager([CommutativeInverseCancellation()])
qc_optimized = pm.run(qc)

# Transpile for backend
compiled_circuit = transpile(qc_optimized, backend=simulator)

# Run
job = simulator.run(compiled_circuit, shots=10000)
result = job.result()
counts = result.get_counts()

print(counts)