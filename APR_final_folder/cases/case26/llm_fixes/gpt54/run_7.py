transpile(circuit, backend)
  

  result_sim.get_counts(circuit)
  

from qiskit import QuantumCircuit, transpile
from qiskit_aer import QasmSimulator

# Build circuit
circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure_all()

# Create backend
backend = QasmSimulator()

# Transpile and run
transpiled_circuit = transpile(circuit, backend)
job = backend.run(transpiled_circuit, shots=1024)
result = job.result()

# Get counts
counts = result.get_counts()  # or result.get_counts(transpiled_circuit)

print(counts)
print(circuit)


  from qiskit import QuantumCircuit, transpile