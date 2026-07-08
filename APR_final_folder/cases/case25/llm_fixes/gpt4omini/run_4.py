from qiskit import QuantumCircuit, Aer, execute, transpile
from qiskit.tools.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))
circuit = QuantumCircuit(bit, bit)

# Remove the reset calls since they are unnecessary here
circuit.x(0)
circuit.x(1)    
circuit.ccx(0, 1, 2)
circuit.measure(bit_lst, bit_lst)

# Draw the circuit to visualize
circuit.draw(output='mpl')

# Run on statevector simulator
backend_sv = Aer.get_backend('statevector_simulator')
transpiled_circuit_sv = transpile(circuit, backend=backend_sv)
statevector = backend_sv.run(transpiled_circuit_sv).result().get_statevector()
print(statevector)

# Run on qasm simulator
backend_qasm = Aer.get_backend('qasm_simulator')
transpiled_circuit_qasm = transpile(circuit, backend=backend_qasm)
counts1 = backend_qasm.run(transpiled_circuit_qasm).result().get_counts()
print(counts1)

# Save results to a file
with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

# Plot histogram of the results
plot_histogram([counts1], legend=['Simulator'])