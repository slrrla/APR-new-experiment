import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit.providers.aer import AerSimulator
from qiskit.providers.aer.library import save_statevector

# XX(t) subcircuit
def XX(target_time):
    XX_qr = QuantumRegister(2)
    XX_qc = QuantumCircuit(XX_qr, name='XX')
    XX_qc.ry(np.pi/2, [0, 1])
    XX_qc.cnot(0, 1)
    XX_qc.rz(2 * target_time, 1)
    XX_qc.cnot(0, 1)
    XX_qc.ry(-np.pi/2, [0, 1])
    return XX_qc

# YY(t) subcircuit
def YY(target_time):
    YY_qr = QuantumRegister(2)
    YY_qc = QuantumCircuit(YY_qr, name='YY')
    YY_qc.rx(np.pi/2, [0, 1])
    YY_qc.cnot(0, 1)
    YY_qc.rz(2 * target_time, 1)
    YY_qc.cnot(0, 1)
    YY_qc.rx(-np.pi/2, [0, 1])
    return YY_qc

# ZZ(t) subcircuit
def ZZ(target_time):
    ZZ_qr = QuantumRegister(2)
    ZZ_qc = QuantumCircuit(ZZ_qr, name='ZZ')
    ZZ_qc.cnot(0, 1)
    ZZ_qc.rz(2 * target_time, 1)
    ZZ_qc.cnot(0, 1)
    return ZZ_qc

def quantum_circuit(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)
    # Prepare initial state:
    # If initial_state is a bitstring like '10', apply X gates to qubits where bit == '1'.
    if isinstance(initial_state, str):
        if len(initial_state) != num_qubits:
            raise ValueError("initial_state bitstring length must equal num_qubits")
        # Map initial_state[i] to qubit i (first char -> qubit 0). Adjust if your convention differs.
        for i, bit in enumerate(initial_state):
            if bit == '1':
                qc.x(qr[i])
    else:
        # For a full arbitrary state provide a numeric statevector of length 2^num_qubits
        qc.initialize(initial_state, qr)

    # Append interaction gates pairwise
    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time).to_instruction(), [qr[i], qr[i + 1]])
        qc.append(YY(target_time).to_instruction(), [qr[i], qr[i + 1]])
        qc.append(XX(target_time).to_instruction(), [qr[i], qr[i + 1]])

    # Save statevector instead of measuring when using statevector simulator
    qc.save_statevector(label='sv')
    return qc

# Build circuit and run on statevector simulator
qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state='10')
print(qc)

sim = AerSimulator()                       # modern Aer simulator
t_qc = transpile(qc, sim)
job = sim.run(t_qc)
result = job.result()

# Get statevector (API varies slightly by version; this is common)
statevector = result.get_statevector(t_qc)  # or result.data(0)['statevector']
print("Statevector:", statevector)
