from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# Build example circuit
qr = QuantumRegister(4, "qr")
ghz_circuit = QuantumCircuit(3, name="ghz")
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)

ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

print("Original circuit:")
print(circuit)

dag = circuit_to_dag(circuit)

for node in list(dag.topological_op_nodes()):
    if isinstance(node.op, ControlledGate):
        num_ctrl = node.op.num_ctrl_qubits
        target_qargs = list(node.qargs[num_ctrl:])
        base_gate = node.op.base_gate

        # Build a replacement DAG only for the base gate's qubits
        repl_dag = DAGCircuit()
        repl_qr = QuantumRegister(len(target_qargs), "t")
        repl_dag.add_qreg(repl_qr)

        repl_dag.apply_operation_back(base_gate, repl_qr[:])

        print("\nReplacement circuit:")
        print(dag_to_circuit(repl_dag))

        # Map replacement DAG qubits onto the original target qubits
        wire_map = {repl_qr[i]: target_qargs[i] for i in range(len(target_qargs))}

        dag.substitute_node_with_dag(node, repl_dag, wires=wire_map)

print("\nModified circuit:")
print(dag_to_circuit(dag))