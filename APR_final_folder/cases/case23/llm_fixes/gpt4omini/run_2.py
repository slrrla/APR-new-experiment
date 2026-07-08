from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

   qr = QuantumRegister(2)
   cr = ClassicalRegister(2)

   Qc = QuantumCircuit(qr, cr)

   # Adding a Hadamard gate to the first qubit
   Qc.h(qr[0])
   # Measurement of both qubits
   Qc.measure(qr, cr)

   print('This is the initial state with a Hadamard gate on qubit 0 and measurements')
   print(Qc.draw(output='mpl'))