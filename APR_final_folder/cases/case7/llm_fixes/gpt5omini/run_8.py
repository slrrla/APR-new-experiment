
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

dag = circuit_to_dag(circuit)

for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        num_ctrl = node.op.num_ctrl_qubits
        target_qargs = node.qargs[num_ctrl:]  # original qubits for base gate

        # Build a fresh DAG with new registers (same names/sizes)
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(QuantumRegister(qreg.size, qreg.name))

        # Map original qubits -> qubits in the new DAG
        def map_qubit(orig_q):
            for new_q in unctl_dag.qubits:
                if new_q.register.name == orig_q.register.name and new_q.index == orig_q.index:
                    return new_q
            raise RuntimeError("failed to map qubit {} from original DAG".format(orig_q))

        new_qargs = [map_qubit(q) for q in target_qargs]

        # Apply the base gate to the mapped target qubits in the new DAG
        unctl_dag.apply_operation_back(node.op.base_gate, new_qargs, node.op.params)

        # Substitute the controlled-node with the new DAG containing the base gate
        dag.substitute_node_with_dag(node, unctl_dag)

print(dag_to_circuit(dag))
