from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Create simulator
simulator = AerSimulator()

# Create a quantum circuit with 3 qubits and 3 classical bits
circuit = QuantumCircuit(3, 3)

# Prepare state
circuit.x(0)
circuit.cx(0, 1)

circuit.barrier()

# Measure all qubits into matching classical bits
circuit.measure([0, 1, 2], [0, 1, 2])

# Transpile for the backend, then run
compiled_circuit = transpile(circuit, simulator)
job = simulator.run(compiled_circuit, shots=1000)
result = job.result()

# Get counts
counts = result.get_counts()
print("Total count:", counts)

# Print circuit diagram in a script/terminal
print(circuit.draw())


    from qiskit_aer import AerSimulator
    

    transpile(circuit, backend)
    backend.run(...)