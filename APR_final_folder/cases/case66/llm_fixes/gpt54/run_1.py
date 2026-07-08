from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler import PassManager
import numpy as np

qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

qc.crx(np.pi / 2, 2, 0)

for _ in range(3):
    qc.cx(2, 0)

qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")

# Optional optimization pass if supported by your Qiskit version:
try:
    from qiskit.transpiler.passes import CommutativeInverseCancellation
    qc = PassManager([CommutativeInverseCancellation()]).run(qc)
except Exception:
    pass

compiled_circuit = transpile(qc, backend=simulator)
job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)
