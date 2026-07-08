from qiskit import QuantumCircuit, assemble
from qiskit import Aer, execute
from qiskit.tools.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Create the circuit for statevector simulator
circuit_sv = QuantumCircuit(bit, bit)
circuit_sv.reset(0)
circuit_sv.reset(1)
circuit_sv.reset(2)
circuit_sv.x(0)
circuit_sv.x(1)    
circuit_sv.ccx(0,1,2)
circuit_sv.measure(bit_lst,bit_lst)

# Running on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
statevector = backend.run(assemble(circuit_sv)).result().get_statevector()
print(statevector)

# Create the circuit for qasm simulator (reset to the initial state)
circuit_qasm = QuantumCircuit(bit, bit)
circuit_qasm.reset(0)
circuit_qasm.reset(1)
circuit_qasm.reset(2)
circuit_qasm.x(0)
circuit_qasm.x(1)    
circuit_qasm.ccx(0,1,2)
circuit_qasm.measure(bit_lst, bit_lst)

# Running on the qasm simulator
backend = Aer.get_backend('qasm_simulator')
counts1 = backend.run(assemble(circuit_qasm)).result().get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])
