from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

# Create a 1-qubit circuit
qc = QuantumCircuit(1)

# Get the statevector directly
sv = Statevector.from_instruction(qc)

print(sv)
print(sv.data)


  from qiskit import QuantumCircuit
  from qiskit_aer import AerSimulator

  qc = QuantumCircuit(1)
  sim = AerSimulator(method="statevector")
  result = sim.run(qc).result()