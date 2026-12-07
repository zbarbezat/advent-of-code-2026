from pathlib import Path

HEADER = "==="


def load_cases(n):
    '''
    Read <repo>/<n>/tests.txt and return a list of (name, expected, content).

    File format: each case starts with a header line

        === <name>: <expected>

    followed by the case input. <expected> is one value per part, separated by
    "|" (for example "1 | 4"). Use "?" for a part whose answer is not known yet.
    Blank lines between cases are ignored.
    '''
    path = Path(__file__).parent.parent / str(n) / "tests.txt"
    cases = []
    name, expected, lines = None, None, []

    def flush():
        if name is not None:
            cases.append((name, expected, "\n".join(lines).strip("\n")))

    for line in path.read_text().splitlines():
        if line.startswith(HEADER):
            flush()
            header = line[len(HEADER):].strip()
            name, _, exp = header.rpartition(":")
            if not name:
                name, exp = exp, "?"
            name = name.strip()
            expected = [p.strip() for p in exp.split("|")]
            lines = []
        else:
            lines.append(line)
    flush()
    return cases


def _status(got, expected):
    '''
    Compare solve()'s result with the expected values, part by part.
    solve() may return one value (part 1 only) or a tuple/list (one per part).
    '''
    got_parts = [str(g) for g in got] if isinstance(got, (tuple, list)) else [str(got)]
    checked = False
    for i, exp in enumerate(expected):
        if exp == "?":
            continue
        if i >= len(got_parts) or got_parts[i] != exp:
            return "FAIL", got_parts
        checked = True
    return ("PASS" if checked else "?"), got_parts


def run_tests(n, solve):
    '''
    Run solve(content) on every case in <n>/tests.txt and print a result table.
    Returns True if no case failed.
    '''
    cases = load_cases(n)
    width = max((len(name) for name, _, _ in cases), default=4)
    failed = 0

    for name, expected, content in cases:
        try:
            got = solve(content)
        except Exception as e:
            status, got_text = "ERROR", f"{type(e).__name__}: {e}"
        else:
            status, got_parts = _status(got, expected)
            got_text = " | ".join(got_parts)
        if status in ("FAIL", "ERROR"):
            failed += 1
        print(f"{status:<5}  {name:<{width}}  got {got_text:<9}  expected {' | '.join(expected)}")

    print(f"\n{len(cases) - failed}/{len(cases)} cases did not fail")
    return failed == 0
