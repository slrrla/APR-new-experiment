
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

def apply_measurement(circ):
    c = ClassicalRegister(len(circ.qubits), 'c')
    meas = QuantumCircuit(circ.qregs[0], c)
    meas.barrier(circ.qubits)
    meas.measure(circ.qubits, c)
    qc = circ + meas
    return qc

qr = QuantumRegister(4)
circ = QuantumCircuit(qr)
for i in range(4):
    for j in range(i+1, 4):
        circ.cx(i, j)

qc = apply_measurement(circ)

# Create independent copies for each experiment
circuits = [qc.copy() for _ in range(3)]   # <-- FIX: use qc.copy() (not repeated references)
num_shots = int(1e6)

backend = Aer.get_backend('qasm_simulator')
backend_options = {
    'method': 'automatic',
    'max_parallel_threads': 1,
    'max_parallel_experiments': 1,
    'max_parallel_shots': 1
}
noiseless_qasm_result = execute(circuits, backend, shots=num_shots, backend_options=backend_options).result()
print(noiseless_qasm_result)

backend = Aer.get_backend('qasm_simulator')
backend_options = {
    'method': 'automatic',
    'max_parallel_threads': 1,
    'max_parallel_experiments': 3,
    'max_parallel_shots': 1
}
noiseless_qasm_result = execute(circuits, backend, shots=num_shots, backend_options=backend_options).result()
print(noiseless_qasm_result)
