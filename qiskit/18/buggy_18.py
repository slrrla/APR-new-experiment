from qiskit import *
from qiskit_aer import Aer   #Saumya: Add for compatibility
if __name__ == "__main__":
    backend = Aer.get_backend('statevector_simulator')
    qc = QuantumCircuit(2, 2)
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0,1], [0,1])
   #result = execute(qc, backend, shots=100).result()
    result = backend.run(qc, shots=100).result()  #Saumya: For qiskit_100 and qiskit_111
    
    print(result.get_counts(qc))
