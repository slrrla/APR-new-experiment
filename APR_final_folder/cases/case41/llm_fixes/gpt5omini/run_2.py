
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit.providers.aer import AerSimulator

# XX(t) subcircuit -> return as Instruction
def XX(target_time):
    qc = QuantumCircuit(2, name='XX')
    qc.ry(np.pi/2, [0,1])
    qc.cnot(0,1)
    qc.rz(2*target_time, 1)
    qc.cnot(0,1)
    qc.ry(-np.pi/2, [0,1])
    return qc.to_instruction()

# YY(t) subcircuit
def YY(target_time):
    qc = QuantumCircuit(2, name='YY')
    qc.rx(np.pi/2, [0,1])
    qc.cnot(0,1)
    qc.rz(2*target_time, 1)
    qc.cnot(0,1)
    qc.rx(-np.pi/2, [0,1])
    return qc.to_instruction()

# ZZ(t) subcircuit
def ZZ(target_time):
    qc = QuantumCircuit(2, name='ZZ')
    qc.cnot(0,1)
    qc.rz(2*target_time, 1)
    qc.cnot(0,1)
    return qc.to_instruction()

# create ZZ(t)YY(t)XX(t) circuit and prepare initial state
def quantum_circuit(target_time, num_qubits, initial_state=None):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)
    # handle initial_state:
    # - if None: leave |0...0>
    # - if string of bits (e.g. '10'), apply X to qubits where bit is '1' (rightmost is qubit 0)
    # - if array-like of length 2**num_qubits, use initialize
    if initial_state is not None:
        if isinstance(initial_state, str):
            # treat rightmost char as qubit 0 (LSB), leftmost as qubit n-1
            if len(initial_state) != num_qubits:
                raise ValueError("Bitstring length must equal num_qubits")
            for i, bit in enumerate(reversed(initial_state)):
                if bit == '1':
                    qc.x(qr[i])
        else:
            # assume it's a statevector array of length 2**num_qubits
            qc.initialize(initial_state, qr)

    # append interactions
    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i+1]])
        qc.append(YY(target_time), [qr[i], qr[i+1]])
        qc.append(XX(target_time), [qr[i], qr[i+1]])
    # do NOT measure if we want the statevector; caller can add measurements separately
    return qc

# Example usage: prepare |10> for 2 qubits and get statevector
qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state='10')
print(qc)

# Use AerSimulator and get the statevector
backend = AerSimulator()
tqc = transpile(qc, backend)
job = backend.run(tqc)
result = job.result()
statevector = result.get_statevector(tqc)
print("Statevector:", statevector)
