import numpy as np
import warnings
warnings.filterwarnings("ignore")

from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit_aer import AerSimulator

# XX(t) subcircuit
def XX(target_time):
    qr = QuantumRegister(2)
    qc = QuantumCircuit(qr, name="XX")
    qc.ry(np.pi / 2, [0, 1])
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    qc.ry(-np.pi / 2, [0, 1])
    return qc

# YY(t) subcircuit
def YY(target_time):
    qr = QuantumRegister(2)
    qc = QuantumCircuit(qr, name="YY")
    qc.rx(np.pi / 2, [0, 1])
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    qc.rx(-np.pi / 2, [0, 1])
    return qc

# ZZ(t) subcircuit
def ZZ(target_time):
    qr = QuantumRegister(2)
    qc = QuantumCircuit(qr, name="ZZ")
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    return qc

def prepare_basis_state(qc, bitstring):
    # Qiskit uses little-endian qubit indexing.
    # For bitstring '10' on 2 qubits, this prepares |10>:
    # leftmost bit -> highest-index qubit.
    for qubit, bit in enumerate(reversed(bitstring)):
        if bit == "1":
            qc.x(qubit)

# create ZZ(t)YY(t)XX(t) circuit and prepare initial state
def quantum_circuit(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)

    # prepare computational basis state, e.g. '10'
    prepare_basis_state(qc, initial_state)

    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i + 1]])
        qc.append(YY(target_time), [qr[i], qr[i + 1]])
        qc.append(XX(target_time), [qr[i], qr[i + 1]])

    qc.measure_all()
    return qc

# create circuit
qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state="10")
print(qc)

# Use a shot-based simulator because the circuit contains measurements
backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()

counts = result.get_counts()
print("Counts:", counts)


import numpy as np
import warnings
warnings.filterwarnings("ignore")

from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit_aer import AerSimulator

def XX(target_time):
    qr = QuantumRegister(2)
    qc = QuantumCircuit(qr, name="XX")
    qc.ry(np.pi / 2, [0, 1])
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    qc.ry(-np.pi / 2, [0, 1])
    return qc

def YY(target_time):
    qr = QuantumRegister(2)
    qc = QuantumCircuit(qr, name="YY")
    qc.rx(np.pi / 2, [0, 1])
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    qc.rx(-np.pi / 2, [0, 1])
    return qc

def ZZ(target_time):
    qr = QuantumRegister(2)
    qc = QuantumCircuit(qr, name="ZZ")
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    return qc

def prepare_basis_state(qc, bitstring):
    for qubit, bit in enumerate(reversed(bitstring)):
        if bit == "1":
            qc.x(qubit)

def quantum_circuit_statevector(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)

    prepare_basis_state(qc, initial_state)

    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i + 1]])
        qc.append(YY(target_time), [qr[i], qr[i + 1]])
        qc.append(XX(target_time), [qr[i], qr[i + 1]])

    qc.save_statevector()
    return qc

qc = quantum_circuit_statevector(target_time=0.0, num_qubits=2, initial_state="10")
print(qc)

backend = AerSimulator(method="statevector")
tqc = transpile(qc, backend)
result = backend.run(tqc).result()

statevector = result.get_statevector()
print("Statevector:", statevector)