from qiskit import *
from qiskit.qasm2 import dumps #Saumya: Compatibilty issues so added the import

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''
qc = QuantumCircuit.from_qasm_str(qasm)

#print( qc.qasm() )  This is the actual line changed it to print( dumps(qc) ) for compatibility issues
print( dumps(qc) )   

