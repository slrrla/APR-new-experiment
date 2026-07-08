# intent: qobj_header / circuit metadata passed to execute should be propagated into the result header (issue #7149)
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from unittest import mock

from qiskit import QuantumCircuit
from qiskit.assembler import assemble_circuits
from qiskit.assembler.run_config import RunConfig

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))


class _FakeResult:
    def __init__(self, header):
        self._header = header

    @property
    def header(self):
        return self._header


class _FakeJob:
    def __init__(self, header):
        self._header = header

    def result(self):
        return _FakeResult(self._header)


class _HeaderDict(dict):
    def to_dict(self):
        return dict(self)


class _FakeBackend:
    def name(self):
        return "ibmq_qasm_simulator"


class _FakeProvider:
    def get_backend(self, name):
        return _FakeBackend()


def _run_mut(path):
    """Run the script under a mocked IBMQ/execute layer that emulates the
    real bug: qobj_header dict is dropped, while circuit.metadata is kept."""
    captured = {}

    def fake_execute(experiments, backend=None, qobj_header=None, **kwargs):
        # Emulate the buggy behaviour observed in issue #7149:
        # the qobj_header argument is NOT propagated into the result header,
        # but circuit metadata IS the supported channel for user header data.
        header = _HeaderDict()
        header["backend_name"] = "ibmq_qasm_simulator"
        header["backend_version"] = "0.1.547"

        circ = experiments
        if isinstance(experiments, (list, tuple)):
            circ = experiments[0]
        meta = getattr(circ, "metadata", None)
        if meta:
            header.update(meta)

        captured["header"] = header
        return _FakeJob(header)

    fake_ibmq = mock.MagicMock()
    fake_ibmq.load_account.return_value = _FakeProvider()

    patches = {
        "qiskit.IBMQ": fake_ibmq,
        "qiskit.execute": fake_execute,
    }

    with mock.patch.dict("sys.modules"):
        import qiskit
        with mock.patch.object(qiskit, "IBMQ", fake_ibmq), \
             mock.patch.object(qiskit, "execute", fake_execute):
            runpy.run_path(path)

    return captured.get("header")


class Test(unittest.TestCase):
    def test_intent(self):
        header = _run_mut(MUT)
        self.assertIsNotNone(header, "execute was never called with a circuit")
        d = header.to_dict()
        # INTENT: user header info must show up in the result header
        self.assertIn("test_header", d)
        self.assertEqual(d["test_header"], "test")


if __name__ == '__main__':
    unittest.main(argv=[''])
