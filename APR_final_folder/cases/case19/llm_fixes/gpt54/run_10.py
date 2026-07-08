from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate
import qiskit.quantum_info as qi

# Build a Bell-state circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Optional drawing
# qc.draw("mpl")

# Valid: tensor-product label
op_hi = qi.Operator.from_label("HI")
print("Operator from label 'HI':")
print(op_hi.data)

# Correct way 1: build the CX operator from the gate object
op_cx_gate = qi.Operator(CXGate())
print("\nOperator for CX from CXGate():")
print(op_cx_gate.data)

# Correct way 2: build the CX operator from a circuit
cx_circ = QuantumCircuit(2)
cx_circ.cx(0, 1)
op_cx_circuit = qi.Operator(cx_circ)
print("\nOperator for CX from circuit:")
print(op_cx_circuit.data)


  from qiskit.circuit.library import HGate, CXGate