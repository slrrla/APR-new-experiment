import numpy as np
import warnings
warnings.filterwarnings('ignore')

from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit_aer import AerSimulator

# XX(t) subcircuit
def XX(target_time):
    qc = QuantumCircuit(2, name='XX')
    qc.ry(np.pi / 2, 0)
    qc.ry(np.pi / 2, 1)
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    qc.ry(-np.pi / 2, 0)
    qc.ry(-np.pi / 2, 1)
    return qc

# YY(t) subcircuit
def YY(target_time):
    qc = QuantumCircuit(2, name='YY')
    qc.rx(np.pi / 2, 0)
    qc.rx(np.pi / 2, 1)
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    qc.rx(-np.pi / 2, 0)
    qc.rx(-np.pi / 2, 1)
    return qc

# ZZ(t) subcircuit
def ZZ(target_time):
    qc = QuantumCircuit(2, name='ZZ')
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    return qc

def quantum_circuit(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)

    # Prepare computational basis state from bitstring
    if len(initial_state) != num_qubits or any(b not in '01' for b in initial_state):
        raise ValueError("initial_state must be a bitstring of length num_qubits.")

    # Qiskit uses little-endian qubit indexing, so reverse the bitstring
    for i, bit in enumerate(reversed(initial_state)):
        if bit == '1':
            qc.x(qr[i])

    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i + 1]])
        qc.append(YY(target_time), [qr[i], qr[i + 1]])
        qc.append(XX(target_time), [qr[i], qr[i + 1]])

    return qc

# create circuit
qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state='10')
qc.save_statevector()
print(qc)

backend = AerSimulator(method='statevector')
tqc = transpile(qc, backend)
result = backend.run(tqc).result()
statevector = result.get_statevector(tqc)

print(statevector)
