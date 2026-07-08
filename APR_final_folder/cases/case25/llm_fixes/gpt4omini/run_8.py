from qiskit import QuantumCircuit, assemble, Aer, execute
from qiskit.tools.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))
circuit = QuantumCircuit(bit, bit)

# Initialize the circuit
circuit.x(0)
circuit.x(1)    
circuit.ccx(0, 1, 2)
circuit.barrier()
circuit.measure(bit_lst, bit_lst)

# Draw the circuit
circuit.draw(output='mpl')

# Execute on statevector simulator
backend_sv = Aer.get_backend('statevector_simulator')
statevector = backend_sv.run(assemble(circuit)).result().get_statevector()
print(statevector)

# Execute on qasm simulator
backend_qasm = Aer.get_backend('qasm_simulator')
counts = backend_qasm.run(assemble(circuit)).result().get_counts()
print(counts)

# Save results to file
with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts}', file=f)

# Plot histogram
plot_histogram(counts, legend=['Simulator'])