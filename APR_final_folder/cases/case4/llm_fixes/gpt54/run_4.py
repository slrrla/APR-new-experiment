from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import CDKMRippleCarryAdder

try:
    from qiskit_aer import Aer
except ImportError:
    from qiskit import Aer

n = 8

p = QuantumCircuit(n)
p.x(0)

q = QuantumCircuit(n)
q.x(0)

adder = CDKMRippleCarryAdder(n)

# Determine the adder layout from its registers.
# For CDKM, the two n-qubit input registers are the first two quantum registers.
a_reg = adder.qregs[0]
b_reg = adder.qregs[1]

adder.compose(p, qubits=a_reg, inplace=True, front=True)
adder.compose(q, qubits=b_reg, inplace=True, front=True)

backend = Aer.get_backend("statevector_simulator")
compiled = transpile(adder, backend)
job = backend.run(compiled)
result = job.result()
statevector = result.get_statevector()

print(statevector)
