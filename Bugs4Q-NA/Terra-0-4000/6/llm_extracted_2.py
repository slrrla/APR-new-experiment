from qiskit import QuantumCircuit, Aer, transpile, assemble, execute
from qiskit.visualization import plot_histogram

# Create a quantum circuit with 16 qubits and 16 classical bits
qc = QuantumCircuit(16, 16)

def pad_QId(circuit, N, qubit):
    for ii in range(N): 
        circuit.barrier(qubit)
        circuit.id(qubit)
    return circuit  

# Apply X gate and padding
qc.x(0)
qc = pad_QId(qc, 1000, 0)  # Using index 0 for the first qubit
qc.measure(0, 0)

# Use Aer's qasm_simulator
backend = Aer.get_backend('qasm_simulator')

# Transpile and execute the circuit
transpiled_circuit = transpile(qc, backend)
qobj = assemble(transpiled_circuit, shots=8192)
result = execute(qc, backend, shots=8192).result()

# Get counts and display the result
counts = result.get_counts(qc)
plot_histogram(counts)