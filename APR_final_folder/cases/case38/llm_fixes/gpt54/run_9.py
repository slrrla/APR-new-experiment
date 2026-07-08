from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Build circuit
qc = QuantumCircuit(2)
qc.save_statevector(label="init")
qc.h(0)
qc.save_statevector(label="after_h")
qc.cx(0, 1)
qc.save_statevector(label="final")

# Run on Aer simulator
backend = AerSimulator()
job = backend.run(qc)
result = job.result()

# Retrieve saved statevectors
data = result.data(0)
init_sv = data["init"]
after_h_sv = data["after_h"]
final_sv = data["final"]

print("Initial statevector:", init_sv)
print("After H:", after_h_sv)
print("Final statevector:", final_sv)


  from qiskit_aer import AerSimulator
  

  backend.run(circuit)