"""Tests for swap_test.py: the verdicts, the open ground and the hard inputs."""
import contextlib
import importlib.util
import io
import pathlib
import tempfile

S = pathlib.Path(__file__).resolve().parents[1] / "skills/positioning-strategist-agent/scripts"
spec = importlib.util.spec_from_file_location("swap_test", S / "swap_test.py")
sw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sw)
PAGE = "Dock scheduling software saves time for every warehouse. " * 8


def run(lines, *rivals, buyers=None, more=(), raw=None):
    out = io.StringIO()
    with tempfile.TemporaryDirectory() as tmp:
        put = lambda n, t: (pathlib.Path(tmp, n).write_bytes(t if isinstance(t, bytes) else t.encode("utf-8")), str(pathlib.Path(tmp, n)))[1]
        args = [put("l.txt", lines), *[put(f"r{i}.txt", r) for i, r in enumerate(rivals)]]
        if buyers is not None:
            args += ["--buyers", put("b.txt", buyers)]
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                rc = sw.main([*args, *more])
            except SystemExit as e:
                rc = e.code
    return rc, out.getvalue()


def test_the_sample():
    d = S / "sample-swap"
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert sw.main([str(d / "lines.txt"), str(d / "rival-north.txt"), str(d / "rival-harbour.txt"), "--buyers", str(d / "buyers.txt")]) == 0
    text = out.getvalue()
    assert "SWAPS: 0 of 7" in text and "YOURS: 6 of 9" in text and "SWAPS: 0 of 6" in text
    assert "OPEN GROUND, said by two buyers or more and on no rival's page: fine (2), phone (2)" in text


def test_every_line_swaps_is_exit_one():
    rc, out = run("Acme saves time with dock scheduling.\n", PAGE)
    assert rc == 1 and "SWAPS: 0 of 4" in out


def test_the_product_name_is_not_a_word_of_your_own():
    assert "only you:   nothing" in run("Acme saves time\n", PAGE)[1]
    assert "only you:   nothing" in run("Dock software from Acme\n", PAGE, more=("--name", "Acme"))[1]


def test_an_empty_or_thin_page_is_never_a_pass():
    rc, out = run("Acme stops fines\n", "Loading")
    assert rc == 2 and "NOT READ  r0.txt: only 1 words" in out and "nothing was compared" in out
    rc, out = run("Acme stops fines for truckers\n", "", PAGE)
    assert rc == 0 and "NOT READ  r0.txt" in out and "against 1 rival page" in out
    assert run("", PAGE)[0] == 2
    assert run("...\n", PAGE)[0] == 1


def test_html_other_languages_and_marks():
    page = "<html><body><script>var fine='fine';</script><p>" + "Büro, Rechnung &amp; Zeit sparen heute. " * 12 + "</p></body></html>"
    rc, out = run("Kontor spart Mahnungen, \"ohne\" Rechnung\n", page.encode("utf-8-sig"))
    assert rc == 0 and "they too:   rechnung" in out and "mahnungen" in out.split("they too")[0]
    assert "against 1 rival page" in run("Acme stops fines for truckers\n", PAGE.encode("utf-16"))[1]


def test_numbers_and_dates_count_as_words():
    out = run("Acme answers in 1,234.50 seconds since 2026-12-31\n", PAGE)[1]
    assert "234" in out and "2026" in out


def test_different_is_not_yours_until_a_buyer_says_it():
    rc, out = run("Acme is the best app\n", PAGE)
    assert rc == 1 and "TOO THIN" in out
    line = "Acme bakes purple bread nightly\n"
    rc, out = run(line, PAGE)
    assert rc == 0 and "DIFFERENT" in out and "YOURS" not in out and "add --buyers" in out
    rc, out = run(line, PAGE, buyers="It rains a lot here\n")
    assert rc == 1 and "DIFFERENT" in out and "no buyer used one of them" in out
    assert "YOURS" in run(line, PAGE, buyers="I need bread nightly\n")[1]
