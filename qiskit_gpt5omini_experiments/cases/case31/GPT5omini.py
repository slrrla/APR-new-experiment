from qiskit import QuantumCircuit, execute, Aer

# Use Aer's qasm_simulator (or AerSimulator in newer installs)
simulator = Aer.get_backend('qasm_simulator')

# Create a Quantum Circuit acting on 3 qubits and 3 classical bits
circuit = QuantumCircuit(3, 3)

# Prepare state: X on qubit 0, CNOT from 0 to 1
circuit.x(0)
circuit.cx(0, 1)
circuit.barrier()

# Measure qubit i into classical bit (2 - i) so output string prints q0q1q2
circuit.measure([0,1,2], [2,1,0])

# Execute
job = execute(circuit, simulator, shots=1000)
result = job.result()
counts = result.get_counts(circuit)
print("\nTotal count:", counts)

# If you want to display the circuit in text form:
print(circuit.draw(output='text'))
