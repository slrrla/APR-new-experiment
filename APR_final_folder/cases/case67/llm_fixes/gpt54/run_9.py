p = PassManager([CollectCliffords(), CommutativeInverseCancellation()])
  qc = p.run(qc)
  

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

# Create registers and circuit
qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

# Quantum operations
qc.iswap(qreg[3], qreg[1])
qc.h(qreg[1])

# Measurements
qc.measure(qreg, creg)

# Simulator backend
simulator = Aer.get_backend("aer_simulator")

# Let transpile handle optimization safely
compiled_circuit = transpile(qc, backend=simulator, optimization_level=1)

# Run
job = simulator.run(compiled_circuit, shots=500)
result = job.result()
counts = result.get_counts()

print(counts)


  from qiskit import Aer