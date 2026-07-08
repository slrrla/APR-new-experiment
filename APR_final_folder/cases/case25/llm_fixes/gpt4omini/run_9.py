from qiskit import QuantumCircuit, assemble
from qiskit import Aer, execute
from qiskit.tools.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Create and initialize the circuit
circuit = QuantumCircuit(bit, bit)
circuit.reset(bit_lst)  # Reset all qubits
circuit.x(0)
circuit.x(1)    
circuit.ccx(0, 1, 2)
circuit.barrier()
circuit.measure(bit_lst, bit_lst)

# Statevector simulation
backend_sv = Aer.get_backend('statevector_simulator')
statevector = backend_sv.run(assemble(circuit)).result().get_statevector()
print(statevector)

# QASM simulation
circuit_qasm = QuantumCircuit(bit, bit)  # Create a new circuit for QASM
circuit_qasm.reset(bit_lst)  # Reset all qubits
circuit_qasm.x(0)
circuit_qasm.x(1)    
circuit_qasm.ccx(0, 1, 2)
circuit_qasm.barrier()
circuit_qasm.measure(bit_lst, bit_lst)

backend_qasm = Aer.get_backend('qasm_simulator')
counts1 = backend_qasm.run(assemble(circuit_qasm)).result().get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])