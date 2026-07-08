from qiskit import Aer, execute, QuantumCircuit

if __name__ == "__main__":
    backend = Aer.get_backend('statevector_simulator')
    qc = QuantumCircuit(2, 2)  # Only instantiate once
    qc.h(0)                     # Apply Hadamard gate to qubit 0
    qc.cx(0, 1)                 # Apply CNOT gate with control qubit 0 and target qubit 1
    qc.measure([0, 1], [0, 1])  # Measure both qubits into classical bits
    result = execute(qc, backend, shots=100).result()  # Specify shots correctly
    print(result.get_counts(qc))  # Print the counts of measurement outcomes