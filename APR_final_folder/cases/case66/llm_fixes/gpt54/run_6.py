from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import CommutativeInverseCancellation
import numpy as np

qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

# Valid controlled rotation
qc.crx(np.pi / 2, qreg[2], qreg[0])

# Replace control-flow loop with explicit gates
for _ in range(3):
    qc.cx(qreg[2], qreg[0])

# Measurements
qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")

# Now the pass operates on a standard gate-based circuit
pm = PassManager([CommutativeInverseCancellation()])
optimized_qc = pm.run(qc)

compiled_circuit = transpile(optimized_qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)


  from qiskit_aer import AerSimulator
  simulator = AerSimulator()