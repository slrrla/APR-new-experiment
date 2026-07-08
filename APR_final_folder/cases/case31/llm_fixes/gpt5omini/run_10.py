from qiskit import QuantumCircuit, execute, Aer
# Use Aer's qasm_simulator (ensure qiskit-aer is installed)
simulator = Aer.get_backend('qasm_simulator')

circuit = QuantumCircuit(3, 3)
circuit.x(0)
circuit.cx(0, 1)
circuit.barrier()

# Map qubits [2,1,0] -> classical bits [0,1,2]
# This makes the printed bitstring correspond to q2 q1 q0 left-to-right.
circuit.measure([2, 1, 0], [0, 1, 2])

job = execute(circuit, simulator, shots=1000)
result = job.result()
counts = result.get_counts(circuit)
print("\nTotal count:", counts)
print(circuit.draw())
