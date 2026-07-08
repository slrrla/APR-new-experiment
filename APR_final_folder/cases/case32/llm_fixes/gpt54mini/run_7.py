from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

def apply_measurement(circ):
    c = ClassicalRegister(len(circ.qubits), 'c')
    circ.add_register(c)  # Add classical register to the main circuit
    circ.barrier()  # Add a barrier for visual separation in the circuit
    circ.measure(circ.qubits, c)  # Measure qubits into classical bits
    return circ

qr = QuantumRegister(4)
circ = QuantumCircuit(qr)
for i in range(4):
    for j in range(i + 1, 4):
        circ.cx(i, j)

qc = apply_measurement(circ)
circuits = [qc for _ in range(3)]
num_shots = int(1e6)

backend = Aer.get_backend('qasm_simulator')
backend_options = {'method': 'automatic', 'max_parallel_threads': 1, 'max_parallel_experiments': 1, 'max_parallel_shots': 1}
noiseless_qasm_result = backend.run(circuits, shots=num_shots, **backend_options).result()
print(noiseless_qasm_result)

backend_options['max_parallel_experiments'] = 3
noiseless_qasm_result = backend.run(circuits, shots=num_shots, **backend_options).result()
print(noiseless_qasm_result)