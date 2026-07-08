from qiskit import QuantumCircuit, assemble
from qiskit import Aer, execute
from qiskit.tools.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Create the quantum circuit
circuit = QuantumCircuit(bit, bit)
circuit.reset(0)
circuit.reset(1)
circuit.reset(2)
circuit.x(0)
circuit.x(1)    
circuit.ccx(0, 1, 2)
circuit.barrier()
circuit.measure(bit_lst, bit_lst)

# Draw the circuit
circuit.draw(output='mpl')

# Run on statevector simulator
backend_sv = Aer.get_backend('statevector_simulator')
statevector = backend_sv.run(assemble(circuit)).result().get_statevector()
print(statevector)

# Run on qasm simulator
backend_qasm = Aer.get_backend('qasm_simulator')
counts1 = backend_qasm.run(assemble(circuit)).result().get_counts()
print(counts1)

# Save results to a file
with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

# Plot histogram of counts
plot_histogram([counts1], legend=['Simulator'])