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
circuit.draw(output='mpl')

# Execute on statevector simulator
backend = Aer.get_backend('statevector_simulator')
statevector = backend.run(assemble(circuit)).result().get_statevector()
print(statevector)

# Create a new circuit for the qasm simulator
circuit_qasm = QuantumCircuit(bit, bit)
circuit_qasm.reset(0)
circuit_qasm.reset(1)
circuit_qasm.reset(2)
circuit_qasm.x(0)
circuit_qasm.x(1)    
circuit_qasm.ccx(0, 1, 2)
circuit_qasm.barrier()
circuit_qasm.measure(bit_lst, bit_lst)

# Execute on qasm simulator
backend = Aer.get_backend('qasm_simulator')
counts1 = backend.run(assemble(circuit_qasm)).result().get_counts()
print(counts1)

# Save results to file
with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

# Plot histogram
plot_histogram([counts1], legend=['Simulator'])