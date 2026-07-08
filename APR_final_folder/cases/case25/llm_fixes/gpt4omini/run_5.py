from qiskit import QuantumCircuit, assemble
from qiskit import Aer, execute
from qiskit.tools.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Initialize the circuit
circuit = QuantumCircuit(bit, bit)

# First run with statevector_simulator
circuit.reset(0)
circuit.reset(1)
circuit.reset(2)
circuit.x(0)
circuit.x(1)    
circuit.ccx(0, 1, 2)
circuit.measure(bit_lst, bit_lst)

# Get results from statevector simulator
backend = Aer.get_backend('statevector_simulator')
statevector = backend.run(assemble(circuit)).result().get_statevector()
print(statevector)

# Reinitialize the circuit for the QASM simulator
circuit = QuantumCircuit(bit, bit)
circuit.reset(0)
circuit.reset(1)
circuit.reset(2)
circuit.x(0)
circuit.x(1)    
circuit.ccx(0, 1, 2)
circuit.measure(bit_lst, bit_lst)

# Get results from QASM simulator
backend = Aer.get_backend('qasm_simulator')
counts1 = backend.run(assemble(circuit)).result().get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])