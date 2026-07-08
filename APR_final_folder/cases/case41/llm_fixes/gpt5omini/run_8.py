
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit.providers.aer import AerSimulator

# XX(t) subcircuit
def XX(target_time):
    QR = QuantumRegister(2)
    qc = QuantumCircuit(QR, name='XX')
    qc.ry(np.pi/2, [0,1])
    qc.cnot(0,1)
    qc.rz(2*target_time, 1)
    qc.cnot(0,1)
    qc.ry(-np.pi/2, [0,1])
    return qc

# YY(t) subcircuit
def YY(target_time):
    QR = QuantumRegister(2)
    qc = QuantumCircuit(QR, name='YY')
    qc.rx(np.pi/2, [0,1])
    qc.cnot(0,1)
    qc.rz(2*target_time, 1)
    qc.cnot(0,1)
    qc.rx(-np.pi/2, [0,1])
    return qc

# ZZ(t) subcircuit
def ZZ(target_time):
    QR = QuantumRegister(2)
    qc = QuantumCircuit(QR, name='ZZ')
    qc.cnot(0,1)
    qc.rz(2*target_time, 1)
    qc.cnot(0,1)
    return qc

# create ZZ(t)YY(t)XX(t) circuit and prepare initial state
def quantum_circuit(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)
    # Prepare initial state:
    if isinstance(initial_state, str):
        if len(initial_state) != num_qubits:
            raise ValueError("initial_state bit string length must equal num_qubits")
        # Interpret the string left-to-right as qubit indices 0..n-1
        for idx, bit in enumerate(initial_state):
            if bit == '1':
                qc.x(qr[idx])
    else:
        # assume initial_state is a valid statevector (list/np.array)
        qc.initialize(initial_state, qr)
    # append two-qubit gates along chain
    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i+1]])
        qc.append(YY(target_time), [qr[i], qr[i+1]])
        qc.append(XX(target_time), [qr[i], qr[i+1]])
    # NOTE: Do not measure if you want the statevector output
    return qc

# Build circuit (prepare |10> by bit-string)
qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state='10')
print(qc)

# Run on statevector simulator (modern API)
sim = AerSimulator()
tqc = transpile(qc, sim)
result = sim.run(tqc).result()
statevector = result.get_statevector(tqc)
print("Statevector:", statevector)
