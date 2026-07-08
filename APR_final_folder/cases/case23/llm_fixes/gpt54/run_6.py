print(Qc.draw(output='mpl'))


print(Qc.draw())


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2, "q")
cr = ClassicalRegister(2, "c")

qc = QuantumCircuit(qr, cr)

print("This is the initial state")
print(qc.draw())
print("")


  fig = qc.draw(output="mpl")
  fig.show()