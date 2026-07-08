from qiskit_aer import QasmSimulator


counts = result_sim.get_counts(circuit)


compiled = transpile(circuit, backend)
job = backend.run(compiled, shots=1024)
result = job.result()
counts = result.get_counts()


from qiskit import QuantumCircuit, transpile
from qiskit_aer import QasmSimulator

# Build circuit
circuit = QuantumCircuit(2, 2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure([0, 1], [0, 1])

# Simulator backend
backend = QasmSimulator()

# Transpile and run
compiled_circuit = transpile(circuit, backend)
job = backend.run(compiled_circuit, shots=1024)
result = job.result()

# Get counts from the executed circuit/result
counts = result.get_counts()

print(counts)
print(circuit)


  from qiskit.providers.aer import QasmSimulator
  

  result.get_counts(compiled_circuit)
  

  from qiskit import *
  

  from qiskit import QuantumCircuit, transpile