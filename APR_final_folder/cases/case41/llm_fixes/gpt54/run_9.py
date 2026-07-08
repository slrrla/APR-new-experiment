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

def prepare_basis_state(qc, bitstring):
    """Prepare computational basis state |bitstring>."""
    n = len(bitstring)
    if qc.num_qubits != n:
        raise ValueError("Bitstring length must match number of qubits.")
    # Qiskit qubit 0 is least-significant in statevector ordering,
    # but circuit drawing is top-to-bottom. This maps the string naturally.
    for i, bit in enumerate(reversed(bitstring)):
        if bit == "1":
            qc.x(i)
        elif bit != "0":
            raise ValueError("Initial state bitstring must contain only '0' or '1'.")

# create ZZ(t)YY(t)XX(t) circuit and prepare initial state
def quantum_circuit(target_time, num_qubits, initial_state, measure=True):
    qr = QuantumRegister(num_qubits, "q")
    qc = QuantumCircuit(qr)

    # Prepare basis state, e.g. '10'
    prepare_basis_state(qc, initial_state)

    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i + 1]])
        qc.append(YY(target_time), [qr[i], qr[i + 1]])
        qc.append(XX(target_time), [qr[i], qr[i + 1]])

    if measure:
        qc.measure_all()

    return qc

# Option 1: get measurement counts
qc_counts = quantum_circuit(target_time=0.0, num_qubits=2, initial_state="10", measure=True)
print(qc_counts)

backend_counts = AerSimulator()
tqc_counts = transpile(qc_counts, backend_counts)
result_counts = backend_counts.run(tqc_counts, shots=1024).result()
counts = result_counts.get_counts()
print("Counts:", counts)

# Option 2: get final statevector (remove measurements and save statevector)
qc_sv = quantum_circuit(target_time=0.0, num_qubits=2, initial_state="10", measure=False)
qc_sv.save_statevector()

backend_sv = AerSimulator(method="statevector")
tqc_sv = transpile(qc_sv, backend_sv)
result_sv = backend_sv.run(tqc_sv).result()
statevector = result_sv.get_statevector()
print("Statevector:", statevector)