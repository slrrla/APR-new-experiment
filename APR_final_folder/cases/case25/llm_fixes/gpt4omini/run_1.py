from qiskit import QuantumCircuit, assemble
from qiskit import Aer, execute
from qiskit.tools.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Create the circuit
circuit = QuantumCircuit(bit, bit)
circuit.reset(0)
circuit.reset(1)
circuit.reset(2)
circuit.x(0)
circuit.x(1)
circuit.ccx(0, 1, 2)
circuit.measure(bit_lst, bit_lst)

# Draw the circuit
circuit.draw(output='mpl')

# Run on the statevector simulator
backend_sv = Aer.get_backend('statevector_simulator')
statevector = backend_sv.run(assemble(circuit)).result().get_statevector()
print(statevector)

# Create a new circuit for the qasm simulator
circuit_qasm = circuit.copy()

# Run on the qasm simulator
backend_qasm = Aer.get_backend('qasm_simulator')
counts1 = backend_qasm.run(assemble(circuit_qasm)).result().get_counts()
print(counts1)

# Write results to file
with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

# Plot histogram
plot_histogram([counts1], legend=['Simulator'])