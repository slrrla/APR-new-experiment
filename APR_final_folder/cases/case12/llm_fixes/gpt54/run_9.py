from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import Aer

# Create registers
qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)

# Apply H to both qubits
qc.h(qr)

# Measure qubits into the existing classical register
qc.measure(qr, cr)

# Run on simulator
backend = Aer.get_backend('qasm_simulator')
result = backend.run(qc, shots=1024).result()

# Print counts
print(result.get_counts(qc))


  from qiskit import QuantumCircuit
  from qiskit_aer import Aer

  qc = QuantumCircuit(2)
  qc.h([0, 1])
  qc.measure_all()

  backend = Aer.get_backend('qasm_simulator')
  result = backend.run(qc, shots=1024).result()
  print(result.get_counts(qc))