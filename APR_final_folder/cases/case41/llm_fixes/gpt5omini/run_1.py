
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit.providers.aer import AerSimulator

# XX(t) subcircuit
def XX(target_time):
    XX_qc = QuantumCircuit(2, name='XX')
    XX_qc.ry(np.pi/2, [0,1])
    XX_qc.cx(0,1)
    XX_qc.rz(2*target_time, 1)
    XX_qc.cx(0,1)
    XX_qc.ry(-np.pi/2, [0,1])
    return XX_qc.to_instruction()

# YY(t) subcircuit
def YY(target_time):
    YY_qc = QuantumCircuit(2, name='YY')
    YY_qc.rx(np.pi/2, [0,1])
    YY_qc.cx(0,1)
    YY_qc.rz(2*target_time, 1)
    YY_qc.cx(0,1)
    YY_qc.rx(-np.pi/2, [0,1])
    return YY_qc.to_instruction()

# ZZ(t) subcircuit
def ZZ(target_time):
    ZZ_qc = QuantumCircuit(2, name='ZZ')
    ZZ_qc.cx(0,1)
    ZZ_qc.rz(2*target_time, 1)
    ZZ_qc.cx(0,1)
    return ZZ_qc.to_instruction()

# create ZZ(t)YY(t)XX(t) circuit and prepare in initial state
def quantum_circuit(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)
    # prepare computational-basis initial_state given as bitstring like '10'
    if isinstance(initial_state, str):
        if len(initial_state) != num_qubits:
            raise ValueError("Length of bitstring must equal num_qubits")
        # assume left-most char corresponds to qubit 0
        for i, bit in enumerate(initial_state):
            if bit == '1':
                qc.x(qr[i])
    else:
        # assume initial_state is an amplitude vector matching 2^num_qubits
        qc.initialize(initial_state, qr)

    zz = ZZ(target_time)
    yy = YY(target_time)
    xx = XX(target_time)

    for i in range(0, num_qubits - 1):
        qc.append(zz, [qr[i], qr[i+1]])
        qc.append(yy, [qr[i], qr[i+1]])
        qc.append(xx, [qr[i], qr[i+1]])

    # do NOT measure if you want the statevector
    return qc

# build circuit (example)
qc = quantum_circuit(target_time=0.5, num_qubits=2, initial_state='10')
print(qc)

# run with AerSimulator and get statevector
backend = AerSimulator()
tqc = transpile(qc, backend)
job = backend.run(tqc)
result = job.result()
statevec = result.get_statevector(tqc)
print("Statevector:", statevec)
