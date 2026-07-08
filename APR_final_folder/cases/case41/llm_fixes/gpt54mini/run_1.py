import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit.providers.aer import AerSimulator
from qiskit.providers.aer.library import save_statevector

# XX(t) subcircuit
def XX(target_time):
    XX_qr = QuantumRegister(2)
    XX_qc = QuantumCircuit(XX_qr, name='XX')

    XX_qc.ry(np.pi/2, [0, 1])
    XX_qc.cx(0, 1)
    XX_qc.rz(2 * target_time, 1)
    XX_qc.cx(0, 1)
    XX_qc.ry(-np.pi/2, [0, 1])
    return XX_qc

# YY(t) subcircuit
def YY(target_time):
    YY_qr = QuantumRegister(2)
    YY_qc = QuantumCircuit(YY_qr, name='YY')

    YY_qc.rx(np.pi/2, [0, 1])
    YY_qc.cx(0, 1)
    YY_qc.rz(2 * target_time, 1)
    YY_qc.cx(0, 1)
    YY_qc.rx(-np.pi/2, [0, 1])
    return YY_qc

# ZZ(t) subcircuit
def ZZ(target_time):
    ZZ_qr = QuantumRegister(2)
    ZZ_qc = QuantumCircuit(ZZ_qr, name='ZZ')

    ZZ_qc.cx(0, 1)
    ZZ_qc.rz(2 * target_time, 1)
    ZZ_qc.cx(0, 1)
    return ZZ_qc

# create ZZ(t)YY(t)XX(t) circuit and prepare in initial state
def quantum_circuit(target_time, num_qubits, initial_state='10'):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)

    # Prepare computational basis state from bitstring
    # Qiskit uses little-endian convention: qubit 0 is rightmost bit.
    for i, bit in enumerate(reversed(initial_state)):
        if bit == '1':
            qc.x(qr[i])

    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i+1]])
        qc.append(YY(target_time), [qr[i], qr[i+1]])
        qc.append(XX(target_time), [qr[i], qr[i+1]])

    qc.save_statevector()
    return qc

qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state='10')
print(qc)

backend = AerSimulator(method='statevector')
tqc = transpile(qc, backend)
result = backend.run(tqc).result()
statevector = result.get_statevector()

print(statevector)
