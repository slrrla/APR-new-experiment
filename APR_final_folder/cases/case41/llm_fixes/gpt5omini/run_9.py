
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit.providers.aer import AerSimulator

# (subcircuit functions XX, YY, ZZ unchanged)

def quantum_circuit(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr, name='H')
    # prepare basis state from bitstring (LSB = qubit 0 in Qiskit)
    if isinstance(initial_state, str):
        # Qiskit uses q_{n-1}...q_0 ordering for basis labels; apply X on qubit i for reversed string
        for i, bit in enumerate(reversed(initial_state)):
            if bit == '1':
                qc.x(qr[i])
    else:
        # if user provided a numerical statevector, use initialize
        qc.initialize(initial_state, qr)

    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i+1]])
        qc.append(YY(target_time), [qr[i], qr[i+1]])
        qc.append(XX(target_time), [qr[i], qr[i+1]])
    # do not measure if you want to inspect statevector
    return qc

# build and run
qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state='10')
backend = AerSimulator(method='statevector')
tqc = transpile(qc, backend)
job = backend.run(tqc)
result = job.result()
state = result.get_statevector(tqc)
print(state)
