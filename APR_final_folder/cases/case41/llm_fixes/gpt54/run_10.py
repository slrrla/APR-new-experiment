import numpy as np
import warnings
warnings.filterwarnings("ignore")

from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit_aer import AerSimulator

# XX(t) subcircuit
def XX(target_time):
    qc = QuantumCircuit(2, name="XX")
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
    qc = QuantumCircuit(2, name="YY")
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
    qc = QuantumCircuit(2, name="ZZ")
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    return qc

# Build unitary circuit for statevector simulation
def quantum_circuit(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits, "q")
    qc = QuantumCircuit(qr)

    # Prepare computational basis state |10> for 2 qubits.
    # In Qiskit little-endian convention, |10> means qubit 1 = 1, qubit 0 = 0.
    if initial_state == "10":
        qc.x(qr[1])
    elif initial_state == "01":
        qc.x(qr[0])
    elif initial_state == "11":
        qc.x(qr[0])
        qc.x(qr[1])
    elif initial_state != "00":
        raise ValueError("Only basis states '00', '01', '10', '11' are handled here.")

    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i + 1]])
        qc.append(YY(target_time), [qr[i], qr[i + 1]])
        qc.append(XX(target_time), [qr[i], qr[i + 1]])

    # Required for AerSimulator statevector retrieval
    qc.save_statevector()
    return qc

# Create circuit
qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state="10")
print(qc)

# Statevector simulation
backend = AerSimulator(method="statevector")
tqc = transpile(qc, backend)
result = backend.run(tqc).result()

statevector = result.get_statevector(tqc)
print("Final statevector:")
print(statevector)


import numpy as np
import warnings
warnings.filterwarnings("ignore")

from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit_aer import AerSimulator

def XX(target_time):
    qc = QuantumCircuit(2, name="XX")
    qc.ry(np.pi / 2, 0)
    qc.ry(np.pi / 2, 1)
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    qc.ry(-np.pi / 2, 0)
    qc.ry(-np.pi / 2, 1)
    return qc

def YY(target_time):
    qc = QuantumCircuit(2, name="YY")
    qc.rx(np.pi / 2, 0)
    qc.rx(np.pi / 2, 1)
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    qc.rx(-np.pi / 2, 0)
    qc.rx(-np.pi / 2, 1)
    return qc

def ZZ(target_time):
    qc = QuantumCircuit(2, name="ZZ")
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    return qc

def quantum_circuit(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits, "q")
    qc = QuantumCircuit(qr)

    if initial_state == "10":
        qc.x(qr[1])
    elif initial_state == "01":
        qc.x(qr[0])
    elif initial_state == "11":
        qc.x(qr[0])
        qc.x(qr[1])
    elif initial_state != "00":
        raise ValueError("Only basis states '00', '01', '10', '11' are handled here.")

    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i + 1]])
        qc.append(YY(target_time), [qr[i], qr[i + 1]])
        qc.append(XX(target_time), [qr[i], qr[i + 1]])

    qc.measure_all()
    return qc

qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state="10")
print(qc)

backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()

counts = result.get_counts(tqc)
print("Measurement counts:")
print(counts)