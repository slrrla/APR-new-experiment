from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Use Aer's qasm_simulator
simulator = Aer.get_backend("qasm_simulator")

# Create a quantum circuit with 3 qubits and 3 classical bits
circuit = QuantumCircuit(3, 3)

# Apply gates
circuit.x(0)
circuit.cx(0, 1)
circuit.barrier()

# Measure all qubits into corresponding classical bits
circuit.measure([0, 1, 2], [0, 1, 2])

# Transpile for the backend
compiled_circuit = transpile(circuit, simulator)

# Execute the circuit
job = simulator.run(compiled_circuit, shots=1000)
result = job.result()

# Get counts
counts = result.get_counts(compiled_circuit)
print("\nTotal count:", counts)

# Draw the circuit in text form
print(circuit.draw())

# Optional: show histogram
plot_histogram(counts)
plt.show()


  from qiskit import execute, Aer
  job = execute(circuit, backend=simulator, shots=1000)
  

  print(circuit.draw())