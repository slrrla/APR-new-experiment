import numpy as np
import warnings
warnings.filterwarnings("ignore")

from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit_aer import AerSimulator

# XX(t) subcircuit
def XX(target_time):
    qr = QuantumRegister(2)
    qc = QuantumCircuit(qr, name="XX")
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
    qr = QuantumRegister(2)
    qc = QuantumCircuit(qr, name="YY")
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
    qr = QuantumRegister(2)
    qc = QuantumCircuit(qr, name="ZZ")
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    return qc

def prepare_basis_state(qc, bitstring):
    """
    Prepare a computational basis state like '10' on the circuit qubits.
    Qiskit qubit 0 is the least-significant bit in statevector ordering,
    so we reverse the string when mapping to qubit indices.
    """
    n = len(bitstring)
    if n != qc.num_qubits:
        raise ValueError("Length of initial_state must match num_qubits.")
    for qubit, bit in enumerate(reversed(bitstring)):
        if bit == "1":
            qc.x(qubit)
        elif bit != "0":
            raise ValueError("initial_state must be a bitstring containing only '0' and '1'.")

# Create ZZ(t)YY(t)XX(t) circuit and prepare initial state
def quantum_circuit(target_time, num_qubits, initial_state, add_measurements=False, save_sv=False):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)

    # Prepare computational basis state, e.g. '10'
    prepare_basis_state(qc, initial_state)

    # Apply nearest-neighbor ZZ, YY, XX blocks
    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i + 1]])
        qc.append(YY(target_time), [qr[i], qr[i + 1]])
        qc.append(XX(target_time), [qr[i], qr[i + 1]])

    if save_sv:
        qc.save_statevector()

    if add_measurements:
        qc.measure_all()

    return qc

# Example 1: statevector simulation
qc_sv = quantum_circuit(
    target_time=0.0,
    num_qubits=2,
    initial_state="10",
    add_measurements=False,
    save_sv=True
)
print(qc_sv)

backend_sv = AerSimulator(method="statevector")
tqc_sv = transpile(qc_sv, backend_sv)
result_sv = backend_sv.run(tqc_sv).result()
statevector = result_sv.get_statevector(tqc_sv)
print("Statevector:", statevector)

# Example 2: shot-based measurement simulation
qc_counts = quantum_circuit(
    target_time=0.0,
    num_qubits=2,
    initial_state="10",
    add_measurements=True,
    save_sv=False
)

backend_counts = AerSimulator()
tqc_counts = transpile(qc_counts, backend_counts)
result_counts = backend_counts.run(tqc_counts, shots=1024).result()
counts = result_counts.get_counts(tqc_counts)
print("Counts:", counts)