from math import pi
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Create a 1-qubit circuit
circuit = QuantumCircuit(1)

# Apply gates
circuit.x(0)
circuit.delay(1, 0, unit='us')   # modern replacement for wait(1e-6, qubit)
circuit.rx(pi, 0)

# Statevector simulation
backend = AerSimulator(method="statevector")
result = backend.run(circuit).result()
outputstate = result.get_statevector(circuit)

print(outputstate)


  from qiskit import transpile
  from qiskit_aer import Aer

  backend = Aer.get_backend("statevector_simulator")
  tcirc = transpile(circuit, backend)
  result = backend.run(tcirc).result()
  state = result.get_statevector(tcirc)