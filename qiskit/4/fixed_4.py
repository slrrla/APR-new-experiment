from qiskit import *
#Saumya: Aer is no longer imported via from qiskit import * in newer versions.
from qiskit_aer import Aer #Saumya: Added this import for compatibility issue for 1.0.0 and 1.1.1
p = QuantumCircuit(8)
p.x(0)
q = QuantumCircuit(8)
q.x(0)

#adder = circuit.library.arithmetic.adders.cdkm_ripple_carry_adder.CDKMRippleCarryAdder(8)
from qiskit.circuit.library import CDKMRippleCarryAdder
adder = CDKMRippleCarryAdder(8)
adder.compose(p, [1,2,3,4,5,6,7,8], inplace=True, front=True)
adder.compose(q, [9,10,11,12,13,14,15,16], inplace=True, front=True)

backend = Aer.get_backend('statevector_simulator')
transpiled_adder = transpile(adder, backend)
job = backend.run(transpiled_adder)


