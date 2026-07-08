
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler.passes import CommutativeInverseCancellation
from qiskit.transpiler import PassManager
import numpy as np

qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

qc.crx(np.pi/2, 2, 0)

# Unroll the loop with plain Python so the circuit is flat (no ForLoopOp)
for _ in range(3):
    qc.cx(2, 0)

qc.measure([0, 1, 2, 3], [0, 1, 2, 3])

simulator = Aer.get_backend("aer_simulator")

# Now the pass can be applied because the circuit is flat (no control-flow ops)
p = PassManager(CommutativeInverseCancellation())
qc = p.run(qc)

compiled_circuit = transpile(qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)
