from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler.passes import CommutativeInverseCancellation
from qiskit.transpiler import PassManager
import numpy as np

qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

qc.crx(np.pi / 2, 2, 0)

for _ in range(3):
    qc.cx(2, 0)

qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")

pm = PassManager([CommutativeInverseCancellation()])
qc_optimized = pm.run(qc)

compiled_circuit = transpile(qc_optimized, backend=simulator)
job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()

print(result)
