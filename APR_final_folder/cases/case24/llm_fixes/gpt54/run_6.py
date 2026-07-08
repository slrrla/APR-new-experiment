from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2, "q")
cr = ClassicalRegister(2, "c")
circuit = QuantumCircuit(qr, cr)

circuit.h(qr[0])
circuit.draw(output="mpl")


  from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
  

  print(circuit.draw())