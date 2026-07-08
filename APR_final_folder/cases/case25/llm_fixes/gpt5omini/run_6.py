
from qiskit import QuantumCircuit, Aer, assemble
from qiskit.tools.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Circuit used to get the statevector (no measurements / no classical regs)
circuit_sv = QuantumCircuit(bit)
# resets are redundant for a freshly created circuit, but kept if desired
circuit_sv.reset(0); circuit_sv.reset(1); circuit_sv.reset(2)
circuit_sv.x(0)
circuit_sv.x(1)
circuit_sv.ccx(0, 1, 2)
circuit_sv.draw(output='mpl')

# Run statevector simulator on the no-measure circuit
backend_sv = Aer.get_backend('statevector_simulator')
job_sv = backend_sv.run(assemble(circuit_sv))
statevector = job_sv.result().get_statevector()
print(statevector)

# Circuit used for sampling (with measurements)
circuit_qasm = QuantumCircuit(bit, bit)
circuit_qasm.reset(0); circuit_qasm.reset(1); circuit_qasm.reset(2)
circuit_qasm.x(0)
circuit_qasm.x(1)
circuit_qasm.ccx(0, 1, 2)
circuit_qasm.barrier()
circuit_qasm.measure(bit_lst, bit_lst)

# Run qasm simulator on the measured circuit
backend_qasm = Aer.get_backend('qasm_simulator')
job_qasm = backend_qasm.run(assemble(circuit_qasm, shots=1024))
counts1 = job_qasm.result().get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])
