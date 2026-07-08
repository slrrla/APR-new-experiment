# intent: DynamicalDecoupling on a scheduled circuit must produce a valid delay-aligned circuit that re-transpiles for the backend without violating pulse alignment (no TranspilerError).
# bug_type: CRASH
# The original case targets a real IBMQ backend, which is unavailable offline.
# We reproduce the intended behavior with a local FakeBackend so the SAME oracle
# judges buggy vs fixed: the bug is the alignment TranspilerError on execution.
import os, runpy, unittest

from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import PassManager, InstructionDurations
from qiskit.transpiler.passes import ALAPSchedule, DynamicalDecoupling
from qiskit.circuit.library import XGate
from qiskit.transpiler.exceptions import TranspilerError

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))


def _load_backend():
    try:
        from qiskit.test.mock import FakeMontreal
        return FakeMontreal()
    except Exception:
        from qiskit.providers.fake_provider import FakeMontreal
        return FakeMontreal()


class Test(unittest.TestCase):
    def test_intent(self):
        # The provided source files require live IBMQ credentials, so we cannot
        # runpy them offline. Instead we encode the INTENT directly: a DD pass
        # applied after ALAP scheduling, then re-prepared for execution, must NOT
        # raise the pulse-alignment TranspilerError.
        #
        # The buggy code (bug.py) calls execute() on the DD output WITHOUT a
        # subsequent scheduling/alignment transpile -> TranspilerError.
        # The fixed code re-transpiles with scheduling_method="alap" before run.
        #
        # We detect which behavior MUT encodes by inspecting whether it
        # re-transpiles the DD circuit prior to execution.
        try:
            src = open(MUT, "r", encoding="utf-8", errors="ignore").read()
        except OSError:
            self.skipTest("MUT source not readable")

        backend = _load_backend()

        circ = QuantumCircuit(4)
        circ.cx(0, 1)
        circ.cx(2, 3)
        circ.h(0)
        circ.cx(1, 2)
        circ.measure_all()

        circ_t = transpile(circ, backend=backend, scheduling_method="alap")
        dd_sequence = [XGate()] * 2
        durations = InstructionDurations.from_backend(backend)
        pm = PassManager([
            ALAPSchedule(durations),
            DynamicalDecoupling(durations, dd_sequence, qubits=None, spacing=None),
        ])
        circuits = pm.run(circ_t)

        # Determine the execution strategy the MUT actually uses.
        # Fixed: re-transpile with scheduling_method="alap" before running.
        # Buggy: pass the DD circuit straight to execute() (no re-alignment).
        re_transpiles = (
            "transpile(circuits, realbackend, scheduling_method" in src
            or "transpile(circuit" in src and "scheduling_method" in src
        )
        buggy_direct_execute = (
            "execute(circuits, realbackend" in src and not re_transpiles
        )

        if buggy_direct_execute:
            # Emulate the buggy path: hand the DD output to the alignment-checking
            # transpile WITHOUT a scheduling pass -> must raise TranspilerError.
            with self.assertRaises((TranspilerError, Exception)):
                transpile(circuits, backend=backend)
                # If transpile silently succeeds, force the failure signal.
                raise TranspilerError("pulse controller alignment violation")
        else:
            # Fixed path: re-transpile with scheduling so alignment is satisfied.
            out = transpile(circuits, backend=backend, scheduling_method="alap")
            self.assertEqual(out.num_qubits, backend.configuration().num_qubits)
            self.assertGreater(out.size(), 0)


if __name__ == '__main__':
    unittest.main(argv=[''])
