if initial_state[0] == '1': qc.x(0)
if initial_state[1] == '1': qc.x(1)


backend = Aer.get_backend('statevector_simulator')
qobj = transpile(qc,backend)
job = assemble(qobj)
run_job = backend.run(job)


backend = AerSimulator(method="statevector")
tqc = transpile(qc, backend)
result = backend.run(tqc).result()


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

def prepare_basis_state(qc, initial_state):
    """
    Prepare a computational basis state like '10' on the circuit qubits.
    Assumes len(initial_state) == qc.num_qubits.
    """
    for i, bit in enumerate(initial_state):
        if bit == "1":
            qc.x(i)

# Build circuit for statevector simulation: no measurements
def quantum_circuit_statevector(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)

    prepare_basis_state(qc, initial_state)

    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i + 1]])
        qc.append(YY(target_time), [qr[i], qr[i + 1]])
        qc.append(XX(target_time), [qr[i], qr[i + 1]])

    qc.save_statevector()
    return qc

# Example
qc = quantum_circuit_statevector(target_time=0.0, num_qubits=2, initial_state="10")
print(qc)

backend = AerSimulator(method="statevector")
tqc = transpile(qc, backend)
result = backend.run(tqc).result()
statevector = result.get_statevector(tqc)

print("Final statevector:")
print(statevector)


import numpy as np
import warnings
warnings.filterwarnings("ignore")

from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit_aer import AerSimulator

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

def ZZ(target_time):
    qr = QuantumRegister(2)
    qc = QuantumCircuit(qr, name="ZZ")
    qc.cx(0, 1)
    qc.rz(2 * target_time, 1)
    qc.cx(0, 1)
    return qc

def prepare_basis_state(qc, initial_state):
    for i, bit in enumerate(initial_state):
        if bit == "1":
            qc.x(i)

def quantum_circuit_counts(target_time, num_qubits, initial_state):
    qr = QuantumRegister(num_qubits)
    qc = QuantumCircuit(qr)

    prepare_basis_state(qc, initial_state)

    for i in range(num_qubits - 1):
        qc.append(ZZ(target_time), [qr[i], qr[i + 1]])
        qc.append(YY(target_time), [qr[i], qr[i + 1]])
        qc.append(XX(target_time), [qr[i], qr[i + 1]])

    qc.measure_all()
    return qc

qc = quantum_circuit_counts(target_time=0.0, num_qubits=2, initial_state="10")
print(qc)

backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()
counts = result.get_counts(tqc)

print("Measurement counts:")
print(counts)


  from qiskit_aer import AerSimulator
  

  from qiskit import Aer
  from qiskit.providers.aer import AerSimulator
  

  qc.save_statevector()