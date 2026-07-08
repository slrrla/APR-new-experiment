with qc.for_loop(range(3)) as i:
      qc.cx(2, 0)
  

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import UnrollForLoops, CommutativeInverseCancellation
import numpy as np

qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

qc.crx(np.pi / 2, 2, 0)

with qc.for_loop(range(3)):
    qc.cx(2, 0)

qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")

# First unroll control flow, then apply cancellation/optimization passes.
pm = PassManager([
    UnrollForLoops(),
    CommutativeInverseCancellation(),
])

optimized_qc = pm.run(qc)

compiled_circuit = transpile(optimized_qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)


  qc.crx(np.pi / 2, 2, 0)
  qc.cx(2, 0)
  qc.cx(2, 0)
  qc.cx(2, 0)