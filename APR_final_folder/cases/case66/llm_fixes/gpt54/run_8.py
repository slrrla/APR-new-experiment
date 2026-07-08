with qc.for_loop(range(3)) as i:
    qc.cx(2, 0)


for _ in range(3):
    qc.cx(2, 0)


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import CommutativeInverseCancellation
import numpy as np

qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

# Controlled RX: control=q[2], target=q[0]
qc.crx(np.pi / 2, qreg[2], qreg[0])

# Replace control-flow loop with a standard Python loop
for _ in range(3):
    qc.cx(qreg[2], qreg[0])

# Measure all qubits
qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")

# Run transpiler pass on a static circuit
pm = PassManager([CommutativeInverseCancellation()])
qc_optimized = pm.run(qc)

compiled_circuit = transpile(qc_optimized, backend=simulator)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)