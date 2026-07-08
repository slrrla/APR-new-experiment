
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, Aer, transpile

# XX(t) subcircuit
def XX(target_time):
    XX_qr = QuantumRegister(2)
    XX_qc = QuantumCircuit(XX_qr, name='XX')
    XX_qc.ry(np.pi/2, [0,1])
    XX_qc.cnot(0,1)
    XX_qc.rz(2*target_time, 1)
    XX_qc.cnot(0,1)
    XX_qc.ry(-np.pi/2, [0,1])
    return XX_qc

# YY(t) subcircuit
def YY(target_time):
    YY_qr = QuantumRegister(2)
    YY_qc = QuantumCircuit(YY_qr, name='YY')
    YY_qc.rx(np.pi/2, [0,1])
    YY_qc.cnot(0,1)
    YY_qc.rz(2*target_time, 1)
    YY_qc.cnot(0,1)
    YY_qc.rx(-np.pi/2, [0,1])
    return YY_qc

# ZZ(t) subcircuit
def ZZ(target_time):
    ZZ_qr = QuantumRegister(2)
    ZZ_qc = QuantumCircuit(ZZ_qr, name='ZZ')
    ZZ_qc.cnot(0,1)
    ZZ_qc.rz(2*target_time, 1)
    ZZ_qc.cnot(0,1)
    return ZZ_qc

# create ZZ(t)YY(t)XX(t) circuit and prepare in initial state
def quantum_circuit(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)
    # prepare a computational-basis state given by a bitstring like '10'
    if isinstance(initial_state, str):
        # interpret initial_state as MSB..LSB left-to-right, map to qubit indices:
        # we apply X to qubit i if the corresponding bit (from right) is '1'
        for i, bit in enumerate(reversed(initial_state)):
            if bit == '1':
                qc.x(qr[i])
    else:
        # if a statevector is given, use initialize
        qc.initialize(initial_state, qr)

    # construct nearest-neighbour XX/YY/ZZ layers
    for i in range(0, num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i+1]])
        qc.append(YY(target_time), [qr[i], qr[i+1]])
        qc.append(XX(target_time), [qr[i], qr[i+1]])

    qc.measure_all()
    return qc

# build circuit
qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state='10')
print(qc.draw())

# run on qasm simulator (measurements present)
backend = Aer.get_backend('qasm_simulator')
tcirc = transpile(qc, backend)
job = backend.run(tcirc, shots=1024)
result = job.result()
print(result.get_counts())
