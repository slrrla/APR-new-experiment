
from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

qreg = QuantumRegister(1, 'q')
circuit = QuantumCircuit(qreg)

# apply X to the single qubit
circuit.x(qreg[0])

# insert a delay of 1e-6 seconds on the qubit
circuit.delay(1e-6, qreg[0], unit='s')

# apply RX(pi) to the same qubit
circuit.rx(3.1416, qreg[0])

backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
output_state = result.get_statevector(circuit, decimals=3)
print(output_state)
