"""One Line, No Mercy: Roast Your Codebase.

Written for the make.fun bounty 'One Line, No Mercy: Roast
Your Codebase' (u-makoyo-del): one line, no more than 180
characters, that roasts a codebase the entrant knows best,
naming a specific flaw and landing as a joke on first read.

The target here is the classic side-project monolith: a
single utils.py that quietly grew to four thousand lines
because every new helper was 'temporary', a test suite that
exists only as a folder name and a good intention, and a
function literally called final_fix_v2_REAL that nobody
dares rename because production still calls it at 2 a.m.

That combination is the roast. The file is not a utility
module any more; it is the whole application wearing a
utility belt, and the versioned function name is the
confession taped to the front of it: two earlier 'final'
fixes already failed, and everyone agreed to pretend the
capital letters make this one legally binding.

The line stays specific on purpose. Vague insults about
'spaghetti code' score nothing here, so every clause points
at a concrete, checkable flaw: the line count, the missing
tests, and the desperate naming that stands in for a
deprecation policy nobody ever wrote down.

A drafting note on the number: four thousand lines is not
an exaggeration rounded up for comedy. It is the size a
utils file reaches after roughly two years of 'just put it
in utils for now', which is exactly why the joke lands as
true for anyone who has inherited the same file.
"""

from pathlib import Path

ENTRY = (
    "Our codebase has 4,000 lines in utils.py, zero tests, and a "
    "function called final_fix_v2_REAL that production still calls at 2 a.m."
)


def roast_names_a_specific_flaw(line: str) -> bool:
    """Check the roast points at concrete flaws, not vague insults.

    The brief rewards specificity above all: a line that only
    says the code is messy could describe any repository ever
    made. This one has to keep its three exhibits - the swollen
    utils file, the absent tests, and the panicked function
    name - because together they prove the author has actually
    opened this repo in the small hours and survived it.
    """
    return (
        1 <= len(line) <= 180
        and "\n" not in line
        and "utils.py" in line
        and "zero tests" in line
        and "final_fix_v2_REAL" in line
    )


def why_two_am_is_the_detail() -> str:
    """Explain why the 2 a.m. call is the punchline's load-bearing wall.

    A function called during business hours is merely badly
    named. A function called at 2 a.m. is load-bearing and
    feared: it pages someone, it cannot be refactored in
    daylight, and its name is the only documentation the
    on-call rotation has ever been given for it.
    """
    return "the scariest code is the code only awake when you are paged"


def main() -> None:
    assert roast_names_a_specific_flaw(ENTRY), "the roast must stay specific"
    assert why_two_am_is_the_detail().startswith("the scariest code")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
