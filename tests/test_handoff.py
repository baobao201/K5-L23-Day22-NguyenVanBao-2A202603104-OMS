from pathlib import Path
from types import SimpleNamespace

from src.check_handoff import run_pipeline


def prepare(root: Path):
    names = ["config/lab.yaml", "work/images.jsonl", "qc/pack_manifest.jsonl"]
    names += [f"exports/{stage}/{kind}.xml" for stage in ("before", "after") for kind in ("oms", "pose")]
    for name in names:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("fixture", encoding="utf-8")


def capture(monkeypatch, code_for=lambda command: 0):
    calls = []

    def fake_run(command, **kwargs):
        calls.append((command[3:], kwargs))
        return SimpleNamespace(returncode=code_for(command[3:]))

    monkeypatch.setattr("src.check_handoff.subprocess.run", fake_run)
    return calls


def test_missing_inputs_prevent_all_commands_including_strip(tmp_path, monkeypatch):
    calls = capture(monkeypatch)
    assert run_pipeline(tmp_path, "final") == 3
    assert calls == []


def test_before_does_not_require_after_or_strip_metadata(tmp_path, monkeypatch):
    prepare(tmp_path)
    for path in (tmp_path / "exports/after").glob("*.xml"):
        path.unlink()
    original = (tmp_path / "exports/before/oms.xml").read_bytes()
    calls = capture(monkeypatch)
    assert run_pipeline(tmp_path, "before") == 0
    assert [args[0] for args, _ in calls] == ["normalize", "check"]
    assert "--fail-on-confirmed-errors" not in calls[1][0]
    assert (tmp_path / "exports/before/oms.xml").read_bytes() == original
    assert all(options["cwd"] == tmp_path for _, options in calls)


def test_after_rebuilds_both_reports_and_compares_without_stripping(tmp_path, monkeypatch):
    prepare(tmp_path)
    calls = capture(monkeypatch)
    assert run_pipeline(tmp_path, "after") == 0
    assert [args[0] for args, _ in calls] == ["normalize", "check", "normalize", "check", "compare"]
    assert "--fail-on-confirmed-errors" in calls[3][0]


def test_confirmed_error_stops_before_comparison_or_final_mutation(tmp_path, monkeypatch):
    prepare(tmp_path)
    calls = capture(monkeypatch, lambda args: 5 if "--fail-on-confirmed-errors" in args else 0)
    assert run_pipeline(tmp_path, "final") == 5
    assert [args[0] for args, _ in calls] == ["normalize", "check", "normalize", "check"]


def test_final_strips_only_after_checks_and_then_verifies(tmp_path, monkeypatch):
    prepare(tmp_path)
    calls = capture(monkeypatch)
    assert run_pipeline(tmp_path, "final") == 0
    assert [args[0] for args, _ in calls][-3:] == ["compare", "strip-metadata", "verify-submission"]
