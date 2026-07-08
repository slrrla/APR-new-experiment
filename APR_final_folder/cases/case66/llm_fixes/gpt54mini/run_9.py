from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
import numpy as np

qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

qc.crx(np.pi / 2, qreg[2], qreg[0])

# Replace control-flow loop with explicit repeated gates
for _ in range(3):
    qc.cx(qreg[2], qreg[0])

qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")
compiled_circuit = transpile(qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)