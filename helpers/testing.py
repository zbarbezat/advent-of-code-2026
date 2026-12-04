from pathlib import Path

HEADER = "==="


def load_cases(n):
    '''
    Read <repo>/<n>/tests.txt and return a list of (name, expected, content).

    File format: each case starts with a header line

        === <name>: <expected>

    followed by the case input. Use "?" as expected when the answer is not known
    yet. Blank lines between cases are ignored.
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
            name, exp = name.strip(), exp.strip()
            expected = None if exp == "?" else exp
            lines = []
        else:
            lines.append(line)
    flush()
    return cases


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
            got = f"{type(e).__name__}: {e}"
            status = "ERROR"
        else:
            if expected is None:
                status = "?"
            elif str(got) == expected:
                status = "PASS"
            else:
                status = "FAIL"
        if status in ("FAIL", "ERROR"):
            failed += 1
        exp = "?" if expected is None else expected
        print(f"{status:<5}  {name:<{width}}  got {got}  expected {exp}")

    print(f"\n{len(cases) - failed}/{len(cases)} cases did not fail")
    return failed == 0
