from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
import numpy as np

qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

# Original controlled rotation
qc.crx(np.pi / 2, 2, 0)

# Replace control-flow loop with explicit gates so optimization passes can work safely
for _ in range(3):
    qc.cx(2, 0)

qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")

# Let transpile optimize the flat circuit
compiled_circuit = transpile(qc, backend=simulator, optimization_level=2)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)