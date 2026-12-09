import importlib.util
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[1] / "hepv-analyzer.py"
SPEC = importlib.util.spec_from_file_location("hepv_analyzer", SCRIPT)
hepv = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
sys.modules[SPEC.name] = hepv
SPEC.loader.exec_module(hepv)


def test_cli_accepts_valid_values():
    args = hepv.parse_cli(["--duration", "600", "--dt", "0.05"])
    assert args.duration == 600
    assert args.dt == 0.05


@pytest.mark.parametrize(("flag", "value"), [
    ("--duration", "0"), ("--duration", "-1"), ("--duration", "nan"),
    ("--dt", "0"), ("--dpi", "0"),
])
def test_cli_rejects_invalid_values(flag, value):
    with pytest.raises(SystemExit):
        hepv.parse_cli([flag, value])
