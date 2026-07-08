
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit.providers.aer import AerSimulator

# XX(t) subcircuit
def XX(target_time):
    XX_qr = QuantumRegister(2)
    XX_qc = QuantumCircuit(XX_qr, name='XX')
    XX_qc.ry(np.pi/2,[0,1])
    XX_qc.cnot(0,1)
    XX_qc.rz(2*target_time,1)
    XX_qc.cnot(0,1)
    XX_qc.ry(-np.pi/2,[0,1])
    return XX_qc

# YY(t) subcircuit
def YY(target_time):
    YY_qr = QuantumRegister(2)
    YY_qc = QuantumCircuit(YY_qr, name='YY')
    YY_qc.rx(np.pi/2,[0,1])
    YY_qc.cnot(0,1)
    YY_qc.rz(2*target_time,1)
    YY_qc.cnot(0,1)
    YY_qc.rx(-np.pi/2,[0,1])
    return YY_qc

# ZZ(t) subcircuit
def ZZ(target_time):
    ZZ_qr = QuantumRegister(2)
    ZZ_qc = QuantumCircuit(ZZ_qr, name='ZZ')
    ZZ_qc.cnot(0,1)
    ZZ_qc.rz(2*target_time,1)
    ZZ_qc.cnot(0,1)
    return ZZ_qc

def quantum_circuit(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)
    # initialize from a bitstring like '10' -> prepare computational basis |10>
    if isinstance(initial_state, str):
        # convert bitstring to index and build basis vector
        idx = int(initial_state, 2)
        vec = np.zeros(2**num_qubits, dtype=complex)
        vec[idx] = 1.0
        qc.initialize(vec, qr)
    else:
        # if caller provided an actual statevector/list, use it
        qc.initialize(initial_state, qr)

    # append two-qubit interactions
    for i in range(0, num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i+1]])
        qc.append(YY(target_time), [qr[i], qr[i+1]])
        qc.append(XX(target_time), [qr[i], qr[i+1]])

    # Do NOT measure if you want the statevector; remove qc.measure_all()
    return qc

# build circuit preparing |10>
qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state='10')
print(qc)

# Use AerSimulator (modern API) and get the statevector
backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc).result()
# retrieve statevector (API may vary by qiskit version; this works in many versions)
statevector = result.get_statevector(tqc)
print("Statevector:", statevector)
