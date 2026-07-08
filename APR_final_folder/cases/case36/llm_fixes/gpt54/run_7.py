from qiskit import QuantumRegister, QuantumCircuit
from qiskit_aer import Aer
import numpy as np

qubit = QuantumRegister(1, "qubit")
circuit = QuantumCircuit(qubit)

circuit.x(qubit[0])
circuit.delay(1, qubit[0], unit="us")
circuit.rx(np.pi, qubit[0])

backend = Aer.get_backend("statevector_simulator")
job = backend.run(circuit)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)

print(outputstate)


    from qiskit_aer import Aer