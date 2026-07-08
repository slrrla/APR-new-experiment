from qiskit import QuantumCircuit
from qiskit.circuit.library import CDKMRippleCarryAdder
from qiskit_aer import Aer

# 8-qubit input states
p = QuantumCircuit(8)
p.x(0)

q = QuantumCircuit(8)
q.x(0)

# 8-bit ripple-carry adder
adder = CDKMRippleCarryAdder(8)

# Inspecting the adder layout is useful:
# print(adder.num_qubits)
# print(adder.qregs)

# For the standard CDKM adder, map p and q to the two 8-qubit operand registers.
# The exact positions depend on the circuit layout; for the standard full adder
# layout this is typically:
#   qubit 0      : carry-in
#   qubits 1..8  : first operand
#   qubits 9..16 : second operand
#   qubit 17     : carry-out
adder.compose(p, qubits=list(range(1, 9)), inplace=True, front=True)
adder.compose(q, qubits=list(range(9, 17)), inplace=True, front=True)

backend = Aer.get_backend("statevector_simulator")
job = backend.run(adder)
result = job.result()
statevector = result.get_statevector()

print(statevector)
