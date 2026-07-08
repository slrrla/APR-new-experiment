from qiskit import QuantumCircuit
from qiskit.circuit.library import CDKMRippleCarryAdder
from qiskit_aer import Aer

# Build the 8-bit ripple-carry adder
adder = CDKMRippleCarryAdder(8)

# Inspect/register layout:
# Typically qregs are something like:
# [cin(1), a(8), b(8), cout(1)] for kind="full"
#
# We initialize a = 00000001 and b = 00000001 by flipping bit 0 in each operand register.

qregs = adder.qregs
if len(qregs) < 3:
    raise RuntimeError("Unexpected adder register layout.")

# Common layout: cin, a, b, cout
a_reg = qregs[1]
b_reg = qregs[2]

# Set least-significant bit of each input register
adder.x(a_reg[0])
adder.x(b_reg[0])

backend = Aer.get_backend("statevector_simulator")
job = backend.run(adder)
result = job.result()
statevector = result.get_statevector(adder)

print(adder)
print(statevector)


from qiskit import QuantumCircuit
from qiskit.circuit.library import CDKMRippleCarryAdder
from qiskit_aer import Aer

p = QuantumCircuit(8)
p.x(0)

q = QuantumCircuit(8)
q.x(0)

adder = CDKMRippleCarryAdder(8)

qregs = adder.qregs
a_reg = qregs[1]
b_reg = qregs[2]

adder.compose(p, qubits=a_reg[:], inplace=True, front=True)
adder.compose(q, qubits=b_reg[:], inplace=True, front=True)

backend = Aer.get_backend("statevector_simulator")
job = backend.run(adder)
result = job.result()
statevector = result.get_statevector(adder)

print(adder)
print(statevector)


  result = backend.run(adder).result()