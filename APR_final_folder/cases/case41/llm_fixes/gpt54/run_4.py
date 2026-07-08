import numpy as np
import warnings
warnings.filterwarnings('ignore')

from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector

# XX(t) subcircuit
def XX(target_time):
    XX_qr = QuantumRegister(2)
    XX_qc = QuantumCircuit(XX_qr, name='XX')

    XX_qc.ry(np.pi/2, 0)
    XX_qc.ry(np.pi/2, 1)
    XX_qc.cx(0, 1)
    XX_qc.rz(2 * target_time, 1)
    XX_qc.cx(0, 1)
    XX_qc.ry(-np.pi/2, 0)
    XX_qc.ry(-np.pi/2, 1)
    return XX_qc

# YY(t) subcircuit
def YY(target_time):
    YY_qr = QuantumRegister(2)
    YY_qc = QuantumCircuit(YY_qr, name='YY')

    YY_qc.rx(np.pi/2, 0)
    YY_qc.rx(np.pi/2, 1)
    YY_qc.cx(0, 1)
    YY_qc.rz(2 * target_time, 1)
    YY_qc.cx(0, 1)
    YY_qc.rx(-np.pi/2, 0)
    YY_qc.rx(-np.pi/2, 1)
    return YY_qc

# ZZ(t) subcircuit
def ZZ(target_time):
    ZZ_qr = QuantumRegister(2)
    ZZ_qc = QuantumCircuit(ZZ_qr, name='ZZ')

    ZZ_qc.cx(0, 1)
    ZZ_qc.rz(2 * target_time, 1)
    ZZ_qc.cx(0, 1)
    return ZZ_qc

def quantum_circuit(target_time, num_qubits, initial_label):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)

    # Prepare computational basis state correctly
    init_sv = Statevector.from_label(initial_label)
    qc.initialize(init_sv.data, qr)

    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i + 1]])
        qc.append(YY(target_time), [qr[i], qr[i + 1]])
        qc.append(XX(target_time), [qr[i], qr[i + 1]])

    return qc

qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_label='10')
print(qc)

backend = AerSimulator(method='statevector')
qc = qc.save_statevector()
tqc = transpile(qc, backend)
result = backend.run(tqc).result()
statevector = result.get_statevector(tqc)

print(statevector)
