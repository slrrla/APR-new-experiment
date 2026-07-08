
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit.providers.aer import AerSimulator

# XX(t) subcircuit
def XX(target_time):
    XX_qr = QuantumRegister(2)
    XX_qc = QuantumCircuit(XX_qr, name='XX')

    XX_qc.ry(np.pi/2, [XX_qr[0], XX_qr[1]])
    XX_qc.cnot(XX_qr[0], XX_qr[1])
    XX_qc.rz(2 * target_time, XX_qr[1])
    XX_qc.cnot(XX_qr[0], XX_qr[1])
    XX_qc.ry(-np.pi/2, [XX_qr[0], XX_qr[1]])
    return XX_qc

# YY(t) subcircuit
def YY(target_time):
    YY_qr = QuantumRegister(2)
    YY_qc = QuantumCircuit(YY_qr, name='YY')

    YY_qc.rx(np.pi/2, [YY_qr[0], YY_qr[1]])
    YY_qc.cnot(YY_qr[0], YY_qr[1])
    YY_qc.rz(2 * target_time, YY_qr[1])
    YY_qc.cnot(YY_qr[0], YY_qr[1])
    YY_qc.rx(-np.pi/2, [YY_qr[0], YY_qr[1]])
    return YY_qc

# ZZ(t) subcircuit
def ZZ(target_time):
    ZZ_qr = QuantumRegister(2)
    ZZ_qc = QuantumCircuit(ZZ_qr, name='ZZ')

    ZZ_qc.cnot(ZZ_qr[0], ZZ_qr[1])
    ZZ_qc.rz(2 * target_time, ZZ_qr[1])
    ZZ_qc.cnot(ZZ_qr[0], ZZ_qr[1])
    return ZZ_qc

# create ZZ(t)YY(t)XX(t) circuit and prepare initial state
def quantum_circuit(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)

    # If initial_state is a bitstring (e.g. '10'), prepare basis state by X gates
    if isinstance(initial_state, str):
        if len(initial_state) != num_qubits:
            raise ValueError("Bitstring length must equal num_qubits")
        # Interpret initial_state[i] as the state of qubit i (apply X if '1')
        for i, bit in enumerate(initial_state):
            if bit == '1':
                qc.x(qr[i])
    else:
        # Otherwise assume initial_state is an amplitude vector and initialize whole register
        qc.initialize(initial_state, qr)

    # construct circuit from ZZ(t), YY(t), and XX(t) subcircuits
    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i + 1]])
        qc.append(YY(target_time), [qr[i], qr[i + 1]])
        qc.append(XX(target_time), [qr[i], qr[i + 1]])

    # Do NOT measure if you want the statevector output
    return qc

# create circuit prepared in |10> on 2 qubits
qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state='10')
print(qc)

# simulate with AerSimulator and get statevector
sim = AerSimulator()
tqc = transpile(qc, sim)
result = sim.run(tqc).result()
statevector = result.get_statevector(tqc)
print("Statevector:", statevector)
