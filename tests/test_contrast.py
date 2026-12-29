"""Plain-assert tests for contrast.py with known WCAG pairs."""
import contextlib
import io
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "skills" / "design-lead-agent" / "scripts"))
import contrast  # noqa: E402

CSS = """
:root { --surface: #ffffff; --text: #000000; --text-muted: #777777; --icon-subtle: #949494; }
@media (prefers-color-scheme: dark) {
  :root { --surface: #121212; --text: var(--white); --white: #ffffff; --text-muted: #555555; }
}
"""


def test_known_ratios():
    assert round(contrast.ratio((0, 0, 0), (255, 255, 255)), 1) == 21.0
    assert round(contrast.ratio((0x77, 0x77, 0x77), (255, 255, 255)), 2) == 4.48
    assert contrast.parse_colour("#fff") == (255, 255, 255)


def test_css_themes_roles_and_thresholds():
    table = contrast.roles_from_css(CSS)
    assert set(table) == {"light", "dark"}
    assert "--icon-subtle" in table["light"]["large"]
    assert table["dark"]["text"]["--text"] == (255, 255, 255)
    res = {(t, tn): ok for t, tn, sn, r, need, ok in contrast.check(table)}
    assert res[("light", "--text")] and not res[("light", "--text-muted")]
    assert res[("light", "--icon-subtle")]
    assert not res[("dark", "--text-muted")]


def test_csv_and_exit_codes():
    with tempfile.TemporaryDirectory() as tmp:
        good = pathlib.Path(tmp) / "good.csv"
        good.write_text("theme,role,name,value\nlight,text,body,#222222\nlight,surface,page,#ffffff\n")
        bad = pathlib.Path(tmp) / "bad.csv"
        bad.write_text("theme,role,name,value\nlight,text,hint,#aaaaaa\nlight,surface,page,#ffffff\n")
        with contextlib.redirect_stdout(io.StringIO()):
            assert contrast.main([str(good)]) == 0
            assert contrast.main([str(bad)]) == 1


def _in_empty_dir(body):
    import os
    import tempfile
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            assert not os.path.exists(".crew")
            body(tmp)
        finally:
            os.chdir(old)


def test_scripts_run_with_no_crew_folder():
    import os
    import subprocess
    import sys as _sys
    scripts = sorted((pathlib.Path(__file__).resolve().parents[1] / "skills").glob("*/scripts/*.py"))
    assert scripts
    def body(tmp):
        for s in scripts:
            r = subprocess.run([_sys.executable, "-I", str(s), "--help"], capture_output=True, text=True, cwd=tmp,
                               timeout=60)
            assert r.returncode == 0, (s.name, r.stderr)
        assert not os.path.exists(".crew")
    _in_empty_dir(body)
