
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

# Use AerSimulator
simulator = AerSimulator()

# Create a Quantum Circuit acting on the q register
circuit = QuantumCircuit(3, 3)

# Add a X gate on qubit 0 and a CNOT from qubit 0 to 1
circuit.x(0)
circuit.cx(0, 1)
circuit.barrier()

# Map the quantum measurement to the classical bits
circuit.measure([0, 1, 2], [0, 1, 2])

# Execute the circuit on the simulator
job = simulator.run(circuit, shots=1000)
result = job.result()

# Returns counts
counts = result.get_counts()
print("Total count:", counts)

# Print the circuit (text)
print(circuit.draw(output='text'))
