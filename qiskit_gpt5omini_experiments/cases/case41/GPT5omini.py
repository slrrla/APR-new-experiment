import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit.providers.aer import AerSimulator

# XX(t) subcircuit
def XX(target_time):
    XX_qc = QuantumCircuit(2, name='XX')
    XX_qc.ry(np.pi/2, [0,1])
    XX_qc.cnot(0,1)
    XX_qc.rz(2*target_time, 1)
    XX_qc.cnot(0,1)
    XX_qc.ry(-np.pi/2, [0,1])
    return XX_qc

# YY(t) subcircuit
def YY(target_time):
    YY_qc = QuantumCircuit(2, name='YY')
    YY_qc.rx(np.pi/2, [0,1])
    YY_qc.cnot(0,1)
    YY_qc.rz(2*target_time, 1)
    YY_qc.cnot(0,1)
    YY_qc.rx(-np.pi/2, [0,1])
    return YY_qc

# ZZ(t) subcircuit
def ZZ(target_time):
    ZZ_qc = QuantumCircuit(2, name='ZZ')
    ZZ_qc.cnot(0,1)
    ZZ_qc.rz(2*target_time, 1)
    ZZ_qc.cnot(0,1)
    return ZZ_qc

def quantum_circuit(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)

    # Prepare initial state: accept either a bitstring like '10' or a numeric statevector
    if isinstance(initial_state, str):
        if len(initial_state) != num_qubits:
            raise ValueError("Bitstring length must equal num_qubits")
        # map bitstring to qubits: rightmost bit -> qubit 0 (least significant)
        for i, bit in enumerate(reversed(initial_state)):
            if bit == '1':
                qc.x(qr[i])
    else:
        # assume initial_state is a statevector-like array
        qc.initialize(initial_state, qr)

    # Append two-qubit interactions
    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time).to_gate(), [qr[i], qr[i+1]])
        qc.append(YY(target_time).to_gate(), [qr[i], qr[i+1]])
        qc.append(XX(target_time).to_gate(), [qr[i], qr[i+1]])

    # For statevector simulation: don't measure (measurement would collapse the state)
    return qc

# Build circuit for 2 qubits initialised to |10>
qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state='10')
print(qc.draw())

# Run with AerSimulator statevector backend
backend = AerSimulator(method='statevector')
tqc = transpile(qc, backend)
job = backend.run(tqc)
result = job.result()
statevector = result.get_statevector(tqc)
print("Statevector:", statevector)
