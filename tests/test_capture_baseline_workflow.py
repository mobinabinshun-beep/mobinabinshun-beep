from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class BaselineWorkflowHeredocTests(unittest.TestCase):
    def test_python_heredoc_terminator_is_at_yaml_block_column_zero(self):
        lines = (ROOT / ".github/workflows/capture-live-runtime-baseline.yml").read_text(encoding="utf-8").splitlines()
        start = next(i for i, line in enumerate(lines) if "python - <<'PY'" in line)
        run_index = max(i for i in range(start) if "run: |" in lines[i])
        block_indent = len(lines[run_index + 1]) - len(lines[run_index + 1].lstrip())
        end = next(i for i in range(start + 1, len(lines)) if lines[i].strip() == "PY")
        end_indent = len(lines[end]) - len(lines[end].lstrip())
        self.assertEqual(end_indent, block_indent)
        self.assertGreater(len(lines[start]) - len(lines[start].lstrip()), block_indent)
        self.assertTrue(lines[start + 1].startswith(" " * block_indent))


if __name__ == "__main__":
    unittest.main()
