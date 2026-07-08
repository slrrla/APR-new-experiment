
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

# XX(t) subcircuit as an Instruction
def XX(target_time):
    qc = QuantumCircuit(2, name='XX')
    qc.ry(np.pi/2, [0, 1])
    qc.cnot(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cnot(0, 1)
    qc.ry(-np.pi/2, [0, 1])
    return qc.to_instruction()

# YY(t) subcircuit as an Instruction
def YY(target_time):
    qc = QuantumCircuit(2, name='YY')
    qc.rx(np.pi/2, [0, 1])
    qc.cnot(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cnot(0, 1)
    qc.rx(-np.pi/2, [0, 1])
    return qc.to_instruction()

# ZZ(t) subcircuit as an Instruction
def ZZ(target_time):
    qc = QuantumCircuit(2, name='ZZ')
    qc.cnot(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cnot(0, 1)
    return qc.to_instruction()

def quantum_circuit(target_time, num_qubits, initial_state_label):
    # create main circuit
    qc = QuantumCircuit(num_qubits)
    # prepare initial state from a label like '10' (most portable)
    sv = Statevector.from_label(initial_state_label)
    qc.initialize(sv.data, qc.qubits)  # initialize with statevector amplitudes
    # append two-qubit interaction blocks
    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [i, i + 1])
        qc.append(YY(target_time), [i, i + 1])
        qc.append(XX(target_time), [i, i + 1])
    # NOTE: do not measure if you want the final statevector
    return qc

# build the circuit
qc = quantum_circuit(target_time=0.0, num_qubits=2, initial_state_label='10')
print(qc.draw())

# run on AerSimulator (statevector)
sim = AerSimulator()
tqc = transpile(qc, sim)
job = sim.run(tqc)
result = job.result()
# extract final statevector
final_sv = result.get_statevector(tqc)
print("Final statevector:", final_sv)
