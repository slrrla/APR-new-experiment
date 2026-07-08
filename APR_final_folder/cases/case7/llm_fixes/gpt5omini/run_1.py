
from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

qr = QuantumRegister(4, 'qr')
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

print(circuit)

dag = circuit_to_dag(circuit)
for node in dag.topological_op_nodes():
    # safer check: ControlledGate instances or any op that has base_gate/num_ctrl_qubits
    if isinstance(node.op, ControlledGate) or (hasattr(node.op, "base_gate") and getattr(node.op, "num_ctrl_qubits", 0) > 0):
        # Create a DAG for the un-controlled base gate
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # qargs for the base gate are the node's qargs after the control qubits
        base_qargs = node.qargs[node.op.num_ctrl_qubits:]

        # Apply the base gate into the unctl_dag. Do NOT pass node.op.params as the cargs argument.
        unctl_dag.apply_operation_back(node.op.base_gate, base_qargs)

        print(dag_to_circuit(unctl_dag))
        dag.substitute_node_with_dag(node, unctl_dag)

print(dag_to_circuit(dag))
