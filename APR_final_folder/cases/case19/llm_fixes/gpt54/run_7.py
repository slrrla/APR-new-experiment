from qiskit import QuantumCircuit
from qiskit.circuit.library import HGate, CXGate
import qiskit.quantum_info as qi

# Build a simple Bell-state circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Optional drawing
# qc.draw("mpl")

# Valid: tensor-product label H ⊗ I
op_hi = qi.Operator.from_label('HI')
print("Operator from label 'HI':")
print(op_hi)

# Correct way to construct a CX operator
op_cx = qi.Operator(CXGate())
print("\nOperator for CX gate:")
print(op_cx)

# Alternative: construct from a circuit containing only CX
cx_circuit = QuantumCircuit(2)
cx_circuit.cx(0, 1)
op_cx_from_circuit = qi.Operator(cx_circuit)

print("\nCX operator from circuit:")
print(op_cx_from_circuit)

# Verify they are equal
print("\nCX operators equal:",
      op_cx.equiv(op_cx_from_circuit))


  from qiskit.circuit.library import HGate, CXGate