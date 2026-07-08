from qiskit import QuantumCircuit
import qiskit.quantum_info as qi

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# This is valid: tensor product operator H ⊗ I
op_hi = qi.Operator.from_label('HI')

# Correct way to get the CNOT operator
cnot_circuit = QuantumCircuit(2)
cnot_circuit.cx(0, 1)
op_cx = qi.Operator(cnot_circuit)

print("HI operator:\n", op_hi.data)
print("CX operator:\n", op_cx.data)