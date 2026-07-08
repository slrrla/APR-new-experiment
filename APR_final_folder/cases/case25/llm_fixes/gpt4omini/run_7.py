from qiskit import QuantumCircuit, assemble
from qiskit import Aer, execute
from qiskit.tools.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Create a new instance for the first execution
circuit1 = QuantumCircuit(bit, bit)
circuit1.reset(0)
circuit1.reset(1)
circuit1.reset(2)
circuit1.x(0)
circuit1.x(1)    
circuit1.ccx(0,1,2)
circuit1.barrier()
circuit1.measure(bit_lst, bit_lst)

# Run statevector simulator
backend = Aer.get_backend('statevector_simulator')
statevector = backend.run(assemble(circuit1)).result().get_statevector()
print(statevector)

# Create a new instance for the QASM simulator
circuit2 = QuantumCircuit(bit, bit)
circuit2.reset(0)
circuit2.reset(1)
circuit2.reset(2)
circuit2.x(0)
circuit2.x(1)    
circuit2.ccx(0,1,2)
circuit2.barrier()
circuit2.measure(bit_lst, bit_lst)

# Run QASM simulator
backend = Aer.get_backend('qasm_simulator')
counts1 = backend.run(assemble(circuit2)).result().get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])