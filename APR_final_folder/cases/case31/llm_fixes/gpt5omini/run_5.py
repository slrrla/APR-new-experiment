from qiskit import QuantumCircuit, execute, Aer

simulator = Aer.get_backend('qasm_simulator')

circuit = QuantumCircuit(3, 3)
circuit.x(0)
circuit.cx(0, 1)
circuit.barrier()

# Map qubit 0 -> c2, qubit 1 -> c1, qubit 2 -> c0
# This makes the printed counts string show qubit-order left-to-right
circuit.measure([0, 1, 2], [2, 1, 0])

job = execute(circuit, simulator, shots=1000)
result = job.result()
counts = result.get_counts()
print("\nTotal count:", counts)

circuit.draw()
