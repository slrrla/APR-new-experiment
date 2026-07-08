
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit.providers.aer import AerSimulator

# XX(t) subcircuit
def XX(target_time):
    XX_qr = QuantumRegister(2)
    XX_qc = QuantumCircuit(XX_qr, name='XX')

    XX_qc.ry(np.pi/2, [0,1])
    XX_qc.cnot(0,1)
    XX_qc.rz(2*target_time, 1)
    XX_qc.cnot(0,1)
    XX_qc.ry(-np.pi/2, [0,1])
    return XX_qc

# YY(t) subcircuit
def YY(target_time):
    YY_qr = QuantumRegister(2)
    YY_qc = QuantumCircuit(YY_qr, name='YY')

    YY_qc.rx(np.pi/2, [0,1])
    YY_qc.cnot(0,1)
    YY_qc.rz(2*target_time, 1)
    YY_qc.cnot(0,1)
    YY_qc.rx(-np.pi/2, [0,1])
    return YY_qc

# ZZ(t) subcircuit
def ZZ(target_time):
    ZZ_qr = QuantumRegister(2)
    ZZ_qc = QuantumCircuit(ZZ_qr, name='ZZ')

    ZZ_qc.cnot(0,1)
    ZZ_qc.rz(2*target_time, 1)
    ZZ_qc.cnot(0,1)
    return ZZ_qc

def quantum_circuit(target_time, num_qubits, initial_state_vector):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)
    # initialize all qubits to provided statevector
    qc.initialize(initial_state_vector, qr)
    # construct nearest-neighbour ZZ, YY, XX layers
    for i in range(0, num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i+1]])
        qc.append(YY(target_time), [qr[i], qr[i+1]])
        qc.append(XX(target_time), [qr[i], qr[i+1]])
    # Do NOT measure if you want the statevector
    return qc

# Prepare circuit: for two qubits, |10> corresponds to vector [0,0,1,0]
initial_state = [0, 0, 1, 0]  # |10>
qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state_vector=initial_state)
print(qc)

# Use AerSimulator to get the statevector
sim = AerSimulator(method='statevector')  # method optional; default is statevector for this simulator
tqc = transpile(qc, sim)
job = sim.run(tqc)
result = job.result()
statevec = result.get_statevector(tqc)
print("Final statevector:", statevec)
