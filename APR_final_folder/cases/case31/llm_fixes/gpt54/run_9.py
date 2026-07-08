from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer

# Use Aer's qasm simulator
simulator = Aer.get_backend("qasm_simulator")

# Create a quantum circuit with 3 qubits and 3 classical bits
circuit = QuantumCircuit(3, 3)

# Prepare the state
circuit.x(0)
circuit.cx(0, 1)
circuit.barrier()

# Measure all qubits
circuit.measure([0, 1, 2], [0, 1, 2])

# Transpile for the backend, then run
compiled_circuit = transpile(circuit, simulator)
job = simulator.run(compiled_circuit, shots=1000)

# Get results
result = job.result()
counts = result.get_counts(compiled_circuit)

print("Total counts:", counts)
print(circuit.draw())


  simulator = Aer.get_backend("aer_simulator")