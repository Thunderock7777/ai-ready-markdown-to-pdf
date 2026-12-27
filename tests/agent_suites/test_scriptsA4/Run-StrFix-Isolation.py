from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

append("## STR_FIX CRASH ISOLATION — source-grounded expansion")

# (case name, body, expect_lua_crash)
cases = [
    ("ref", r"See \ref{sec}.", False),
    ("cite", r"See \cite{key}.", False),
    ("url", r"See \url{https://x.com}.", False),
    ("href", r"See \href{https://y.com}{Y}.", False),
    ("footnote", r"See \footnote{Foot}.", False),
    ("label", r"See \label{sec}.", False),
    ("nbsp_braces", r"See \nobreakspace{}.", False),
    ("nbsp_noarg", r"See \nobreakspace.", False),
    ("bigskip_braces", r"See \bigskip{}.", False),
    ("medskip_braces", r"See \medskip{}.", False),
    ("smallskip_braces", r"See \smallskip{}.", False),
    ("newpage_braces", r"See \newpage{}.", False),
    ("clearpage_braces", r"See \clearpage{}.", False),
    ("pagebreak_braces", r"See \pagebreak{}.", False),
    ("newpage_noarg", r"See \newpage.", False),
    ("clearpage_noarg", r"See \clearpage.", False),
    ("pagebreak_noarg", r"See \pagebreak.", False),
    ("hfill_noarg", r"See \hfill.", False),
    ("noindent_noarg", r"See \noindent.", False),
    ("vspace", r"See \vspace{1em}.", False),
    ("hspace_star", r"See \hspace*{1em}.", False),
    ("textsubscript", r"See \textsubscript{x}.", False),
    ("textsuperscript", r"See \textsuperscript{n}.", False),
    ("unicode_scripts", "See xⁿ y₁.", False),
]
for name, body, expect_crash in cases:
    filter_case(
        "SI_" + name,
        "§11.1b B3 str_fix isolation",
        body,
        "expect Lua pb_brace crash" if expect_crash else "no Lua crash expected",
        log_checks=[r"pb_brace"] if expect_crash else None,
        log_not_checks=[r"pb_brace"] if not expect_crash else None,
        report_extras=[
            "Known Lua bug: chained `or` in multiple assignment returns only first capture; `pb_brace` becomes nil."
        ] if expect_crash else [],
    )

print("str_fix isolation done.")
