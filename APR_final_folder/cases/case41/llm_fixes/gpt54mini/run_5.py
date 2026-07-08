import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit_aer import AerSimulator

# XX(t) subcircuit
def XX(target_time):
    qc = QuantumCircuit(2, name='XX')
    qc.ry(np.pi/2, 0)
    qc.ry(np.pi/2, 1)
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    qc.ry(-np.pi/2, 0)
    qc.ry(-np.pi/2, 1)
    return qc

# YY(t) subcircuit
def YY(target_time):
    qc = QuantumCircuit(2, name='YY')
    qc.rx(np.pi/2, 0)
    qc.rx(np.pi/2, 1)
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    qc.rx(-np.pi/2, 0)
    qc.rx(-np.pi/2, 1)
    return qc

# ZZ(t) subcircuit
def ZZ(target_time):
    qc = QuantumCircuit(2, name='ZZ')
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    return qc

# create ZZ(t)YY(t)XX(t) circuit and prepare initial basis state
def quantum_circuit(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)

    # Prepare computational basis state from bitstring
    # Qiskit uses little-endian qubit ordering in bitstrings
    for i, bit in enumerate(reversed(initial_state)):
        if bit == '1':
            qc.x(qr[i])

    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i+1]])
        qc.append(YY(target_time), [qr[i], qr[i+1]])
        qc.append(XX(target_time), [qr[i], qr[i+1]])

    return qc

# create circuit
qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state='10')
print(qc)

backend = AerSimulator(method='statevector')
qc_t = transpile(qc, backend)
result = backend.run(qc_t).result()
statevector = result.get_statevector(qc_t)

print(statevector)
