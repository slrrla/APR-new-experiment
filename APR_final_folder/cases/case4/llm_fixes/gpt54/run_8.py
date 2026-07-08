from qiskit import QuantumCircuit
from qiskit.circuit.library import CDKMRippleCarryAdder
from qiskit_aer import Aer

# Prepare two 8-qubit input circuits
p = QuantumCircuit(8)
p.x(0)  # |00000001>

q = QuantumCircuit(8)
q.x(0)  # |00000001>

# Create the 8-bit ripple-carry adder
adder = CDKMRippleCarryAdder(8)

# Inspect register layout if needed:
# print(adder.qregs)
# Typical layout includes registers for a, b, and carry/helper qubits.

# Map p and q onto the actual adder input registers.
# For CDKMRippleCarryAdder(8), the first 8 qubits are typically one input register,
# and the next 8 qubits are the other input register.
adder.compose(p, qubits=list(range(0, 8)), inplace=True, front=True)
adder.compose(q, qubits=list(range(8, 16)), inplace=True, front=True)

# Simulate
backend = Aer.get_backend("statevector_simulator")
job = backend.run(adder)
result = job.result()
statevector = result.get_statevector(adder)

print(adder)
print(statevector)


  print(adder.qregs)
  print(adder.qubits)
  print(adder.num_qubits)