from qiskit import QuantumCircuit

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
qc.measure_all()

# FIX: specify 'mpl' for matplotlib figure
figure = qc.draw('mpl')
print(type(figure))  # Returns matplotlib Figure
