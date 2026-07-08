qc.p(0.24, 0)
  

from qiskit import QuantumCircuit

qc = QuantumCircuit(1)

# Modern replacement for deprecated u1
qc.p(0.24, 0)

# Print the circuit
print(qc)

# Optional: inspect decomposition
print(qc.decompose())


  from qiskit import QuantumCircuit