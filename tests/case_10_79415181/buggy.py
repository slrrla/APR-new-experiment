from qiskit import QuantumCircuit

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
qc.measure_all()

# BUG: draw() without specifying output format
result = qc.draw()
print(type(result))  # Returns TextDrawing, not a figure
