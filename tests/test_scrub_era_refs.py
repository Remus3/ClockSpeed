"""CS-936.1 - the scrub-era ref guard, graded over throwaway repositories only.

The guard is the ref-guard half of the CS-936 acceptance: it reddens when a
PUSHABLE ref reaches a scrub-era commit. The definition under test (what is
scrub-era, what is pushable, what is retained) is owned by the module docstring
of ``tools/scrub_era_refs.py``; every arm below is one clause of it.

EVERY REPOSITORY IS BUILT IN ``tmp_path`` WITH ``git commit-tree`` and
``git update-ref``. The operator's own git configuration is aimed at paths that
do not exist, and the repository-locating variables are scrubbed through
``tests/git_env.py``, so neither a global config nor an inherited ``GIT_DIR``
can answer for git here.

NOTHING REAL IS NAMED. The markers are the two synthetic subject prefixes the
tool takes as defaults plus a synthetic override; no world name, no needle and
no literal commit id appears anywhere in this file. A commit id is only ever a
value computed at run time inside a throwaway repository, and no arm renders
one: each assertion is bound to a scalar before it is made.
"""

from __future__ import annotations

import importlib.util
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from types import ModuleType
from typing import Final

import pytest

from tests.git_env import scrubbed_env

REPO_ROOT: Final = Path(__file__).resolve().parents[1]
TOOL_SOURCE: Final = REPO_ROOT / "tools" / "scrub_era_refs.py"

#: Seconds one git plumbing call or one CLI run may take in these arms.
TIMEOUT: Final = 60

#: How many default markers the definition names, and the refusal exit code.
MARKER_COUNT: Final = 2
REFUSED: Final = 2

#: The synthetic marker the arms plant. It is the first default marker's text,
#: read back from the tool in ``test_the_default_markers_are_the_two_scrub_era_subjects``.
MARKER: Final = "Phase 0: scaffold"

#: A 40-hex run, the shape the SHA citation gate and the leak arms look for.
HEX40: Final = re.compile(r"[0-9a-f]{40}")


def _load() -> ModuleType:
    """Import ``tools/scrub_era_refs.py`` by path.

    Returns:
        The loaded module.

    Raises:
        ImportError: If the file cannot be loaded.
    """
    spec = importlib.util.spec_from_file_location("clockspeed_scrub_era_refs", TOOL_SOURCE)
    if spec is None or spec.loader is None:
        message = f"could not load {TOOL_SOURCE.name}"
        raise ImportError(message)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


guard = _load()


@dataclass
class Repo:
    """A throwaway repository and the environment its git runs under."""

    path: Path
    env: dict[str, str]
    empty_tree: str = ""
    shas: list[str] = field(default_factory=list)

    def git(self, *args: str) -> str:
        """Run one git command in the repository and return its stripped stdout."""
        completed = subprocess.run(
            ["git", *args],
            cwd=self.path,
            env=self.env,
            capture_output=True,
            timeout=TIMEOUT,
            check=True,
        )
        return completed.stdout.decode("ascii").strip()

    def commit(self, subject: str, *parents: str, body: str = "") -> str:
        """Write one commit carrying ``subject`` (and ``body``); point no ref at it."""
        argv = ["commit-tree", self.empty_tree]
        for parent in parents:
            argv += ["-p", parent]
        text = subject + "\n" + (("\n" + body + "\n") if body else "")
        completed = subprocess.run(
            ["git", *argv],
            cwd=self.path,
            env=self.env,
            input=text.encode("ascii"),
            capture_output=True,
            timeout=TIMEOUT,
            check=True,
        )
        sha = completed.stdout.decode("ascii").strip()
        self.shas.append(sha)
        return sha

    def point(self, ref: str, sha: str) -> None:
        """Point ``ref`` at ``sha``."""
        self.git("update-ref", ref, sha)


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Repo:
    """An empty repository with a synthetic identity and no inherited config."""
    for name in list(os.environ):
        if name.upper() == "GIT_DIR":
            monkeypatch.delenv(name)
    env = scrubbed_env()
    env["GIT_CONFIG_GLOBAL"] = str(tmp_path / "absent" / "gitconfig-global")
    env["GIT_CONFIG_SYSTEM"] = str(tmp_path / "absent" / "gitconfig-system")
    for role in ("AUTHOR", "COMMITTER"):
        env[f"GIT_{role}_NAME"] = "Synthetic"
        env[f"GIT_{role}_EMAIL"] = "synthetic@example.invalid"
    path = tmp_path / "repo"
    path.mkdir()
    made = Repo(path, env)
    made.git("init", "-q")
    made.empty_tree = made.git("write-tree")
    return made


def cli(repo: Repo, *args: str) -> subprocess.CompletedProcess[str]:
    """Run the guard CLI in a fresh interpreter against ``repo``."""
    return subprocess.run(
        [sys.executable, "-B", str(TOOL_SOURCE), "--repo", str(repo.path), *args],
        env=repo.env,
        capture_output=True,
        text=True,
        timeout=TIMEOUT,
        check=False,
    )


# --- the definition: defaults -------------------------------------------------


def test_the_default_markers_are_the_two_scrub_era_subjects() -> None:
    """The defaults are subject prefixes, never a world name or a commit id."""
    markers = tuple(guard.DEFAULT_MARKERS)
    assert MARKER in markers
    assert len(markers) == MARKER_COUNT
    joined = " ".join(markers)
    found = HEX40.search(joined)
    assert found is None


def test_the_default_pushable_prefixes_are_heads_and_tags_only() -> None:
    """refs/archive and refs/remotes are NOT pushable by the definition."""
    assert tuple(guard.PUSHABLE_PREFIXES) == ("refs/heads/", "refs/tags/")


# --- the walk: red and green over a real repository ---------------------------


def test_a_marker_commit_on_a_pushable_branch_reads_red(repo: Repo) -> None:
    """The ref-guard acceptance, red half: a pushable ref reaches a scrub-era commit."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    repo.point("refs/heads/work", planted)

    result = guard.scan(repo.path)

    red = result.red
    hits = result.pushable_hits
    assert red is True
    assert hits == 1


def test_a_marker_commit_reachable_only_from_a_non_pushable_ref_reads_green(repo: Repo) -> None:
    """The ref-guard acceptance, green half: the same commit under refs/archive."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    repo.point("refs/archive/old/local", planted)

    result = guard.scan(repo.path)

    red = result.red
    pushable = result.pushable_hits
    other = result.non_pushable_hits
    assert red is False
    assert pushable == 0
    assert other == 1


def test_a_remote_tracking_ref_is_not_pushable(repo: Repo) -> None:
    """refs/remotes are what was fetched, never what a push sends."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    repo.point("refs/remotes/origin/work", planted)

    result = guard.scan(repo.path)

    red = result.red
    other = result.non_pushable_hits
    assert red is False
    assert other == 1


def test_a_descendant_tip_reaches_the_marker_commit(repo: Repo) -> None:
    """Reachability, not tip identity: a later commit on top still publishes it."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    later = repo.commit("A later commit", planted)
    repo.point("refs/heads/work", later)

    result = guard.scan(repo.path)

    red = result.red
    assert red is True


def test_a_branch_that_does_not_reach_the_marker_is_not_counted(repo: Repo) -> None:
    """One clean pushable branch beside one dirty one: exactly the dirty one counts."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    clean = repo.commit("A clean root")
    repo.point("refs/heads/dirty", planted)
    repo.point("refs/heads/clean", clean)

    result = guard.scan(repo.path)

    hits = result.pushable_hits
    assert hits == 1


def test_a_lightweight_tag_on_the_marker_commit_reads_red(repo: Repo) -> None:
    """refs/tags is pushable (``git push --tags``)."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    repo.point("refs/tags/old", planted)

    result = guard.scan(repo.path)

    red = result.red
    assert red is True


def test_an_annotated_tag_on_the_marker_commit_reads_red(repo: Repo) -> None:
    """A tag object is peeled to the commit it names."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    repo.git("tag", "-a", "-m", "synthetic", "annotated", planted)

    result = guard.scan(repo.path)

    red = result.red
    assert red is True


def test_no_marker_commit_anywhere_reads_green_with_zero_commits(repo: Repo) -> None:
    """The 'unreachable' half of the acceptance: nothing scrub-era exists."""
    clean = repo.commit("A clean root")
    repo.point("refs/heads/main", clean)

    result = guard.scan(repo.path)

    red = result.red
    commits = result.commits
    assert red is False
    assert commits == 0


def test_an_empty_repository_reads_green(repo: Repo) -> None:
    """No refs at all is not a finding and not an error."""
    result = guard.scan(repo.path)

    red = result.red
    commits = result.commits
    assert red is False
    assert commits == 0


# --- the detector: the marker is a SUBJECT PREFIX, nothing looser -------------


def test_a_marker_in_a_body_or_mid_subject_is_not_a_scrub_era_commit(repo: Repo) -> None:
    """The false-positive shape: prose that names the marker is not the commit."""
    mid = repo.commit("Discuss why " + MARKER + " was kept")
    body = repo.commit("A clean root", body=MARKER + ", in the body")
    repo.point("refs/heads/mid", mid)
    repo.point("refs/heads/body", body)

    result = guard.scan(repo.path)

    red = result.red
    commits = result.commits
    assert red is False
    assert commits == 0


def test_the_markers_are_overridable(repo: Repo) -> None:
    """A caller-supplied marker replaces the defaults, it does not extend them."""
    custom = "Synthetic scrub-era subject"
    planted = repo.commit(custom + " and more")
    default_marked = repo.commit(MARKER + ", tier-0 gate")
    repo.point("refs/heads/custom", planted)
    repo.point("refs/heads/default", default_marked)

    result = guard.scan(repo.path, markers=(custom,))

    commits = result.commits
    hits = result.pushable_hits
    assert commits == 1
    assert hits == 1


# --- retention: the named branch is exempt, and only that branch --------------


def test_a_retained_ref_is_counted_as_retained_and_reads_green(repo: Repo) -> None:
    """The deliberate-retention half: the one named branch is not a finding."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    repo.point("refs/heads/archive/local-history", planted)

    result = guard.scan(repo.path)

    red = result.red
    retained = result.retained_hits
    pushable = result.pushable_hits
    assert red is False
    assert retained == 1
    assert pushable == 0


def test_retention_does_not_exempt_any_other_pushable_ref(repo: Repo) -> None:
    """A merge of the retained branch into another branch is exactly what must redden."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    repo.point("refs/heads/archive/local-history", planted)
    repo.point("refs/heads/main", planted)

    result = guard.scan(repo.path)

    red = result.red
    retained = result.retained_hits
    pushable = result.pushable_hits
    assert red is True
    assert retained == 1
    assert pushable == 1


def test_the_retained_set_is_overridable_and_empty_means_no_exemption(repo: Repo) -> None:
    """With no retained ref named, the default branch name earns nothing."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    repo.point("refs/heads/archive/local-history", planted)

    result = guard.scan(repo.path, retained=())

    red = result.red
    assert red is True


# --- environment: an inherited GIT_DIR must not relocate the walk -------------


def test_an_inherited_git_dir_does_not_relocate_the_scan(
    repo: Repo, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The measured incident class: GIT_DIR overrides -C unless the tool scrubs it."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    repo.point("refs/heads/work", planted)
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.setenv("GIT_DIR", str(elsewhere))

    result = guard.scan(repo.path)

    red = result.red
    assert red is True


# --- failure: closed, and quiet -----------------------------------------------


def test_a_path_that_is_not_a_repository_raises_without_echoing_it(tmp_path: Path) -> None:
    """Fail closed with a fixed message that names neither the path nor git's stderr."""
    absent = tmp_path / "not-a-repo-marker-4417"
    absent.mkdir()
    with pytest.raises(guard.ScrubRefsError) as caught:
        guard.scan(absent)

    text = str(caught.value)
    leaked = "not-a-repo-marker-4417" in text
    assert leaked is False
    assert text != ""


# --- the CLI: counts only, exit codes -----------------------------------------


def test_the_cli_exits_one_on_red_and_prints_counts_only(repo: Repo) -> None:
    """Red exits 1; the output carries no ref name, no commit id, no subject."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    repo.point("refs/heads/very-distinctive-branch-name", planted)

    done = cli(repo)

    out = done.stdout + done.stderr
    assert done.returncode == 1
    names_ref = "very-distinctive-branch-name" in out
    names_subject = "tier-0 gate" in out
    has_hex = HEX40.search(out) is not None
    assert names_ref is False
    assert names_subject is False
    assert has_hex is False
    assert "pushable_hits=1" in out
    assert "RED" in out


def test_the_cli_exits_zero_on_green(repo: Repo) -> None:
    """Green exits 0 and says so."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    repo.point("refs/archive/old/local", planted)

    done = cli(repo)

    assert done.returncode == 0
    assert "GREEN" in done.stdout


def test_the_cli_show_refs_is_opt_in(repo: Repo) -> None:
    """Ref names render only on --show-refs, and then only the offending ones."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    repo.point("refs/heads/very-distinctive-branch-name", planted)

    quiet = cli(repo)
    loud = cli(repo, "--show-refs")

    quiet_names = "very-distinctive-branch-name" in quiet.stdout
    loud_names = "very-distinctive-branch-name" in loud.stdout
    assert quiet_names is False
    assert loud_names is True


def test_the_cli_marker_and_retained_flags_override(repo: Repo) -> None:
    """--marker replaces the defaults and --retained-ref replaces the retained set."""
    planted = repo.commit("Synthetic scrub-era subject and more")
    repo.point("refs/heads/kept", planted)

    red = cli(repo, "--marker", "Synthetic scrub-era subject")
    green = cli(
        repo,
        "--marker",
        "Synthetic scrub-era subject",
        "--retained-ref",
        "refs/heads/kept",
    )

    assert red.returncode == 1
    assert green.returncode == 0


def test_the_cli_exits_two_on_a_path_that_is_not_a_repository(repo: Repo, tmp_path: Path) -> None:
    """A refusal is exit 2, never 0 and never 1, and it echoes no path."""
    absent = tmp_path / "not-a-repo-marker-9902"
    absent.mkdir()

    done = subprocess.run(
        [sys.executable, "-B", str(TOOL_SOURCE), "--repo", str(absent)],
        env=repo.env,
        capture_output=True,
        text=True,
        timeout=TIMEOUT,
        check=False,
    )

    out = done.stdout + done.stderr
    leaked = "not-a-repo-marker-9902" in out
    assert done.returncode == REFUSED
    assert leaked is False


@pytest.mark.parametrize(
    "sibling",
    [
        "refs/heads/archive/local-history-x",
        "refs/heads/archive/local-history/sub",
        "refs/heads/archive/local-histor",
        "refs/tags/archive/local-history",
        "refs/tags/archive/local-history-x",
    ],
    ids=["suffix", "child", "truncated", "tag-same-name", "tag-suffix"],
)
def test_retention_matches_the_exact_ref_and_no_sibling(repo: Repo, sibling: str) -> None:
    """The exemption is an exact ref-name match, never a prefix or a namespace match."""
    planted = repo.commit(MARKER + ", tier-0 gate")
    repo.point(sibling, planted)

    result = guard.scan(repo.path)

    red = result.red
    pushable = result.pushable_hits
    retained = result.retained_hits
    assert red is True
    assert pushable == 1
    assert retained == 0
