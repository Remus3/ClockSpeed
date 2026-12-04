"""CS-936.1 - redden when a PUSHABLE ref reaches a scrub-era commit.

WHY THIS EXISTS. The 2026-08-14 PII scrub edited the files FORWARD, so the world
names it removed from the working tree remain in the blobs of the commits BEFORE
it. Those commits are reachable only from one local branch and nothing is
published, so the exposure is latent: the settled decision is private first,
public later, and an unpushed branch is one ``git push --all`` away from being
the thing that publishes it. CS-936's acceptance is either that the history is
unreachable from every pushable ref, or that the branch is deliberately retained
with the retention recorded and a guard that reddens when a pushable ref reaches
a scrub-era commit. This module is that guard. (The other half of the acceptance,
the world-name detector's hardening, is CS-936.3 and is not here.)

DEFINITIONS - each is one clause the arms in ``tests/test_scrub_era_refs.py`` pin.

  scrub-era commit  A commit, on ANY ref, whose SUBJECT LINE STARTS WITH one of
                    :data:`DEFAULT_MARKERS` (or the caller's ``markers``). The
                    set is found at run time from the local refs, so no commit id
                    and no world name is ever written down. A marker that only
                    appears mid-subject or in a body is prose naming the commit,
                    not the commit, and does not count.
  pushable ref      A ref under one of :data:`PUSHABLE_PREFIXES`: ``refs/heads/``
                    and ``refs/tags/``, which is what ``git push --all`` and
                    ``git push --tags`` send. ``refs/archive/`` and
                    ``refs/remotes/`` are NOT pushable: a push sends neither
                    unless a refspec names it, and ``git push --mirror`` is the
                    one verb that would, which is out of scope here.
  reaches           Reachability, not tip identity: a ref reaches a commit when
                    the commit is an ancestor of the ref's tip (``git for-each-ref
                    --contains``), so a later commit on top of a scrub-era one
                    still publishes it. An annotated tag is peeled.
  retained ref      A pushable ref named in :data:`DEFAULT_RETAINED` (or the
                    caller's ``retained``): the one branch whose retention is
                    deliberate and recorded (CS-936, ``archive/local-history``).
                    It is counted, not exempt from being counted, and it
                    exempts ONLY itself: a merge of it into any other pushable
                    ref reddens. An empty ``retained`` means no exemption.

VERDICT. Red when at least one pushable, non-retained ref reaches a scrub-era
commit. Green otherwise, including when no scrub-era commit exists at all (the
history-unreachable half of the acceptance).

CLI (exit 0 green, 1 red, 2 refused)::

    python tools/scrub_era_refs.py [--repo DIR] [--marker TEXT ...]
                                   [--retained-ref REF ...] [--show-refs]

Its output is counts only: no commit id, no subject and no ref name, because a
branch name is free text that could carry a name it should not. ``--show-refs``
is an explicit opt-in that prints the names of the offending pushable refs
(never the retained one, never a commit id). A refusal prints a fixed line: it
echoes neither a path nor git's own stderr, and it never renders an environment
value.

WHAT IT NEVER DOES. It reads refs and commit subjects with git plumbing and
writes nothing: no ref, no config, no file. It never deletes or moves a branch.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Final

# `tools` carries no __init__.py, so the sibling resolver is imported under its
# BARE name (CS-910), the way tools/census_axis.py does it.
_TOOLS_DIR: Final = Path(__file__).resolve().parent
if str(_TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(_TOOLS_DIR))

from toolpath import resolve_tool  # noqa: E402

#: Subject prefixes of the two commits the scrub edited forward (the scaffold
#: commit and the interpreter-resolution fix). Subjects, never a world name.
DEFAULT_MARKERS: Final[tuple[str, ...]] = ("Phase 0: scaffold", "Fix interpreter resolution")

#: Ref namespaces a push sends by default (``--all`` and ``--tags``).
PUSHABLE_PREFIXES: Final[tuple[str, ...]] = ("refs/heads/", "refs/tags/")

#: The one deliberately retained branch (CS-936).
DEFAULT_RETAINED: Final[tuple[str, ...]] = ("refs/heads/archive/local-history",)

#: Seconds one git call may take before the guard refuses.
GIT_TIMEOUT: Final = 300

#: Variables that relocate or reconfigure a git child (``GIT_DIR`` overrides
#: ``-C``). Compared upper-cased: Windows folds environment keys.
_RELOCATING: Final[frozenset[str]] = frozenset(
    {
        "GIT_DIR",
        "GIT_WORK_TREE",
        "GIT_INDEX_FILE",
        "GIT_COMMON_DIR",
        "GIT_OBJECT_DIRECTORY",
        "GIT_ALTERNATE_OBJECT_DIRECTORIES",
        "GIT_NAMESPACE",
        "GIT_CEILING_DIRECTORIES",
        "GIT_CONFIG_PARAMETERS",
        "GIT_CONFIG_COUNT",
    }
)
_RELOCATING_PREFIXES: Final[tuple[str, ...]] = ("GIT_CONFIG_KEY_", "GIT_CONFIG_VALUE_")


class ScrubRefsError(Exception):
    """The guard could not read the repository; the reason is fixed and quiet."""

    def __init__(self, reason: str) -> None:
        """Carry ``reason``, a fixed phrase naming a git verb and a return code."""
        super().__init__(reason)
        self.reason = reason


@dataclass(frozen=True)
class Result:
    """What one scan found. Counts are the report; ``offending`` is opt-in."""

    commits: int = 0
    pushable_hits: int = 0
    retained_hits: int = 0
    non_pushable_hits: int = 0
    offending: tuple[str, ...] = field(default=(), repr=False)

    @property
    def red(self) -> bool:
        """Whether a pushable, non-retained ref reaches a scrub-era commit."""
        return self.pushable_hits > 0


def _git_env() -> dict[str, str]:
    """This environment minus every repository-relocating variable, replace off."""
    env = {
        name: value
        for name, value in os.environ.items()
        if name.upper() not in _RELOCATING and not name.upper().startswith(_RELOCATING_PREFIXES)
    }
    env["GIT_NO_REPLACE_OBJECTS"] = "1"
    return env


def _git(repo: Path, args: list[str]) -> str:
    """Run one read-only git command in ``repo`` and return its stdout.

    Raises:
        ScrubRefsError: With a fixed message, if git cannot run, times out or
            exits non-zero. Neither the path nor git's stderr is carried.
    """
    verb = args[0]
    git = resolve_tool("git")
    if git is None:
        raise ScrubRefsError("git could not run (not on PATH)")
    try:
        completed = subprocess.run(
            [git, "-C", str(repo), *args],
            env=_git_env(),
            capture_output=True,
            timeout=GIT_TIMEOUT,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        message = f"git {verb} could not run ({type(exc).__name__})"
        raise ScrubRefsError(message) from None
    if completed.returncode != 0:
        message = f"git {verb} failed (rc={completed.returncode})"
        raise ScrubRefsError(message)
    return completed.stdout.decode("utf-8", errors="replace")


def _scrub_era_commits(repo: Path, markers: Sequence[str]) -> list[str]:
    """Every commit on any ref whose subject starts with a marker."""
    listing = _git(repo, ["log", "--all", "--format=%H %s"])
    found: list[str] = []
    for line in listing.splitlines():
        sha, _, subject = line.partition(" ")
        if sha and any(subject.startswith(marker) for marker in markers):
            found.append(sha)
    return found


def _refs_reaching(repo: Path, sha: str) -> list[str]:
    """Every ref whose tip has ``sha`` as an ancestor (annotated tags peeled)."""
    listing = _git(repo, ["for-each-ref", "--contains", sha, "--format=%(refname)"])
    return [line for line in listing.splitlines() if line]


def scan(
    repo: Path,
    markers: Sequence[str] = DEFAULT_MARKERS,
    retained: Sequence[str] = DEFAULT_RETAINED,
    pushable: Sequence[str] = PUSHABLE_PREFIXES,
) -> Result:
    """Classify every ref that reaches a scrub-era commit.

    Args:
        repo: The repository to read.
        markers: Subject prefixes that identify a scrub-era commit.
        retained: Full ref names whose retention is deliberate.
        pushable: Ref prefixes a push sends.

    Returns:
        The counts, and the offending ref names for an opt-in rendering.

    Raises:
        ScrubRefsError: If git cannot read the repository.
    """
    commits = _scrub_era_commits(repo, markers)
    reaching: set[str] = set()
    for sha in commits:
        reaching.update(_refs_reaching(repo, sha))
    retained_set = frozenset(retained)
    pushable_hits: list[str] = []
    retained_hits = 0
    non_pushable = 0
    for ref in sorted(reaching):
        if not ref.startswith(tuple(pushable)):
            non_pushable += 1
        elif ref in retained_set:
            retained_hits += 1
        else:
            pushable_hits.append(ref)
    return Result(
        commits=len(commits),
        pushable_hits=len(pushable_hits),
        retained_hits=retained_hits,
        non_pushable_hits=non_pushable,
        offending=tuple(pushable_hits),
    )


def render(result: Result, *, show_refs: bool = False) -> str:
    """The one-line report, counts only unless ``show_refs`` opts in."""
    verdict = "RED" if result.red else "GREEN"
    line = (
        f"scrub_era_refs: {verdict} commits={result.commits} "
        f"pushable_hits={result.pushable_hits} retained_hits={result.retained_hits} "
        f"non_pushable_hits={result.non_pushable_hits}"
    )
    if show_refs and result.offending:
        line += "\n" + "\n".join(f"offending: {ref}" for ref in result.offending)
    return line


def main(argv: list[str] | None = None) -> int:
    """CLI entry point: 0 green, 1 red, 2 refused."""
    parser = argparse.ArgumentParser(
        description="Redden when a pushable ref reaches a scrub-era commit."
    )
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--marker", action="append", dest="markers")
    parser.add_argument("--retained-ref", action="append", dest="retained")
    parser.add_argument("--show-refs", action="store_true")
    args = parser.parse_args(argv)
    markers = tuple(args.markers) if args.markers else DEFAULT_MARKERS
    retained = tuple(args.retained) if args.retained else DEFAULT_RETAINED
    try:
        result = scan(args.repo, markers=markers, retained=retained)
    except ScrubRefsError as exc:
        print("scrub_era_refs: REFUSED " + exc.reason, file=sys.stderr)
        return 2
    print(render(result, show_refs=args.show_refs))
    return 1 if result.red else 0


if __name__ == "__main__":
    sys.exit(main())
