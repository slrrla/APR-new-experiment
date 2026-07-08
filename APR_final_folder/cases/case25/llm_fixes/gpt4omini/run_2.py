from qiskit import QuantumCircuit, assemble, Aer, execute
from qiskit.tools.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))
circuit = QuantumCircuit(bit, bit)

# Removed the reset operations as they are unnecessary
circuit.x(0)
circuit.x(1)    
circuit.ccx(0, 1, 2)
circuit.barrier()
circuit.measure(bit_lst, bit_lst)

# Draw the circuit
circuit.draw(output='mpl')

# Execute on statevector simulator
backend_sv = Aer.get_backend('statevector_simulator')
job_sv = execute(circuit, backend_sv)
statevector = job_sv.result().get_statevector()
print(statevector)

# Execute on qasm simulator
backend_qasm = Aer.get_backend('qasm_simulator')
job_qasm = execute(circuit, backend_qasm, shots=1024)
counts1 = job_qasm.result().get_counts()
print(counts1)

# Save results to file
with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

# Plotting the histogram
plot_histogram(counts1, legend=['Simulator'])