from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
qc.append(qc.cx(0, 1).to_gate(label='Label'), [0, 1])
