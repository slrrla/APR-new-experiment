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

def quantum_circuit(target_time, num_qubits, initial_statevector):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)
    qc.initialize(initial_statevector, qc.qubits)

    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time).to_instruction(), [qr[i], qr[i+1]])
        qc.append(YY(target_time).to_instruction(), [qr[i], qr[i+1]])
        qc.append(XX(target_time).to_instruction(), [qr[i], qr[i+1]])

    qc.save_statevector()
    return qc

# |10> for 2 qubits is [0, 0, 1, 0] in Qiskit's little-endian convention
initial_statevector = [0, 0, 1, 0]

qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_statevector=initial_statevector)

backend = AerSimulator(method='statevector')
tqc = transpile(qc, backend)
result = backend.run(tqc).result()
statevector = result.get_statevector()

print(qc)
print(statevector)
