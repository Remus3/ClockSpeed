"""CS-1439 - the diagnostics panel owns the Endpoints and World sections.

THE CLAIM. ``clockspeed/surface/web/panel_diagnostics.js`` (``MOD`` below)
renders what ``app.js`` used to write into two static sections of
``index.html``: the Endpoints table (one row per published route) and the World
facts (the masked token, five scalars, five counts and the unmodelled note).
It reads ``data.probes`` - one fact row per ``ROUTES`` row, published by the
seam - and ``data.world``, and nothing else. Page order is then ONE roster:
the section order is the script-tag order and no static markup sits above the
panel host.

WHY THE SEAM GAINS A KEY. ``bodyData`` drops the HTTP code, the status word,
``blocked_by`` and ``detail`` of a probe, so a panel handed only ``data.health``
could not show the rows the page has always shown. ``panelData(...).probes`` is
that missing fact, built where the probe results already are.

Part 1 of three (the module and the seam); the page markup, the server's asset
table and the web-asset arms follow in part 2, and ``dashboard_probe`` learns
the module in part 3.
"""

from __future__ import annotations

import itertools
import json
import re
import shutil
from typing import TYPE_CHECKING, Any, Final

import pytest

from clockspeed.surface.api import pending
from tests.surface import panel_harness
from tests.surface.test_panel_advice_layout import parse_rules
from tests.surface.test_panel_seam import code_only, read_module

if TYPE_CHECKING:
    from collections.abc import Mapping, Sequence
    from pathlib import Path

#: The module under test.
MOD: Final = "panel_diagnostics.js"

#: The seam script, read for the sentinel arms.
SEAM: Final = "app.js"

#: The page, read for the markup arms.
INDEX: Final = "index.html"

#: The four names the seam no longer holds: the renderers and tables that moved.
MOVED_NAMES: Final = ("renderEndpoints", "renderWorld", "COUNT_LABELS", "WORLD_SCALARS")

#: The ids the page keeps: the header, the refresh control, the badges and the host.
KEPT_IDS: Final = ("pin", "refresh", "badge-registry", "badge-world", "panels")

#: An HTML comment, a script tag, and the host's opening tag.
_HTML_COMMENT: Final = re.compile(r"<!--[\s\S]*?-->")
_SCRIPT_TAG: Final = re.compile(r'<script src="([^"]+)" defer></script>')
_HOST_OPEN: Final = '<div id="panels">'

#: The id the panel registers under, and so the id of its section.
PANEL_ID: Final = "diagnostics"

#: The one non-heading line the host ships, and the words it carries.
SENTINEL_ID: Final = "panels-reading"

#: The keys one fact row holds, exactly.
ROW_KEYS: Final = (
    "template",
    "method",
    "http",
    "status",
    "pill",
    "blocked_by",
    "source",
    "detail",
)

#: The nine ids that left index.html, plus the three headings the panel names.
PANEL_IDS: Final = (
    "probe-note",
    "endpoint-rows",
    "world-note",
    "world-facts",
    "count-scroller",
    "count-table",
    "count-rows",
    "unmodeled-note",
    "unmodeled-list",
)
HEADING_IDS: Final = ("h-endpoints", "h-world", "h-unmodeled")

#: The six column headings of the endpoint table, in order.
ENDPOINT_COLUMNS: Final = ("Route", "Method", "HTTP", "Status", "Blocked by", "Read from")

#: The word a row carries when nothing was asked, and the seam's source words.
NOT_PROBED: Final = "not probed"
UNREACHABLE: Final = "unreachable"
FROM_HEALTH: Final = "/api/health"
FROM_PROBE: Final = "probed"

#: The wording the panel prints when it was handed no probe result at all.
NO_PROBE_TEXT: Final = "no probe result was handed to this panel"

#: The pointer sentence every unmodelled note ends with.
POINTER: Final = (
    "the Unmodelled content panel below lists each one, with the save it was first read in"
)

#: Node's own reading of the seam: a driver that loads app.js against a private
#: stand-in whose nodes set ``parentNode`` on ``appendChild`` - the one thing the
#: shared harness stand-in does not do and the reading-line arms need.
_SEAM_DRIVER: Final = r""""use strict";

var fs = require("node:fs");
var path = require("node:path");
var vm = require("node:vm");

var request = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
var known = Object.create(null);

function makeNode(tag) {
  var node = {
    tagName: String(tag).toUpperCase(),
    className: "",
    id: "",
    hidden: false,
    childNodes: [],
    attributes: Object.create(null),
    scrollWidth: 0,
    clientWidth: 0,
    parentNode: null
  };
  var ownText = "";
  node.appendChild = function (child) {
    if (child.parentNode) {
      child.parentNode.removeChild(child);
    }
    node.childNodes.push(child);
    child.parentNode = node;
    if (child.id) {
      known[child.id] = child;
    }
    return child;
  };
  node.removeChild = function (child) {
    var at = node.childNodes.indexOf(child);
    if (at < 0) {
      throw new Error("the node is not a child of this parent");
    }
    node.childNodes.splice(at, 1);
    child.parentNode = null;
    if (child.id && known[child.id] === child) {
      delete known[child.id];
    }
    return child;
  };
  node.setAttribute = function (name, value) {
    node.attributes[name] = String(value);
  };
  node.getAttribute = function (name) {
    return name in node.attributes ? node.attributes[name] : null;
  };
  node.removeAttribute = function (name) {
    delete node.attributes[name];
  };
  node.addEventListener = function () {
    return undefined;
  };
  Object.defineProperty(node, "firstChild", {
    get: function () {
      return node.childNodes.length ? node.childNodes[0] : null;
    }
  });
  Object.defineProperty(node, "textContent", {
    get: function () {
      return ownText;
    },
    set: function (value) {
      node.childNodes.length = 0;
      ownText = String(value);
    }
  });
  return node;
}

var loose = ["refresh", "pin", "badge-registry", "badge-world"];

globalThis.document = {
  createElement: makeNode,
  createTextNode: function (value) {
    var node = makeNode("#text");
    node.textContent = value;
    return node;
  },
  getElementById: function (id) {
    if (known[id]) {
      return known[id];
    }
    if (loose.indexOf(id) >= 0) {
      var made = makeNode("div");
      made.id = id;
      known[id] = made;
      return made;
    }
    return null;
  },
  querySelectorAll: function () {
    return [];
  },
  activeElement: null
};
globalThis.window = {
  addEventListener: function () {
    return undefined;
  }
};
globalThis.fetch = function () {
  return new Promise(function () {
    return undefined;
  });
};

var host = makeNode("div");
host.id = "panels";
known.panels = host;
if (request.sentinel) {
  var reading = makeNode("p");
  reading.id = "panels-reading";
  reading.textContent = "reading ...";
  host.appendChild(reading);
}

globalThis.PROBES = request.probes;
vm.runInThisContext(fs.readFileSync(path.join(request.web_dir, "app.js"), "utf8"), {
  filename: "app.js"
});
(request.scripts || []).forEach(function (name) {
  vm.runInThisContext(fs.readFileSync(path.join(request.web_dir, name), "utf8"), {
    filename: name
  });
});
var result = vm.runInThisContext("(function () {" + request.expr + "})()");
process.stdout.write(JSON.stringify(result === undefined ? null : result));
"""

#: Distinguishes the scratch folders of repeated calls sharing one tmp_path.
_RUN_COUNTER: Final = itertools.count()

#: The probe results of a repaint, shaped as ``probeRoute`` returns them: a
#: health body naming liveness, a refusal that names a blocker and a detail, a
#: route that never answered, and a body whose ``detail`` is not a string.
SAMPLE_PROBES: Final[Mapping[str, Any]] = {
    "/api/health": {
        "reached": True,
        "http": 200,
        "body": {
            "status": "ok",
            "data": {
                "endpoints": {
                    "/api/advice/<id>/derivation": "live",
                    "/api/solve": "not_implemented",
                }
            },
        },
    },
    "/api/world": {
        "reached": True,
        "http": 503,
        "body": {
            "status": "unavailable",
            "blocked_by": "ITEM-7",
            "detail": "no world is loaded",
        },
    },
    "/api/registry": {"reached": False, "http": None, "body": None},
    "/api/advice": {"reached": True, "http": 200, "body": {"status": "ok", "detail": 5}},
}


def _seam(
    tmp_path: Path,
    expr: str,
    *,
    probes: Mapping[str, Any] | None = None,
    sentinel: bool = True,
    web_dir: Path | None = None,
    scripts: Sequence[str] = (),
) -> Any:
    """Run ``expr`` after loading ``app.js`` under the private stand-in.

    Args:
        tmp_path: Scratch directory.
        expr: A function body; its return value is reported as JSON.
        probes: Exposed to ``expr`` as ``PROBES``.
        sentinel: Whether the host starts with the reading line in it.
        web_dir: The asset directory to load from; the shipped one by default.
        scripts: Further scripts loaded after ``app.js``, in this order.

    Returns:
        The JSON-decoded return value.
    """
    node = shutil.which("node")
    if node is None:
        pytest.fail("node is not on PATH, so nothing was graded; a skip would read as a pass")
    scratch = tmp_path / f"seam_driver_{next(_RUN_COUNTER)}"
    scratch.mkdir(parents=True, exist_ok=True)
    script = scratch / "seam_driver.cjs"
    script.write_bytes(_SEAM_DRIVER.encode("ascii"))
    request = scratch / "request.json"
    request.write_bytes(
        json.dumps(
            {
                "web_dir": str(web_dir or panel_harness.WEB_DIR),
                "scripts": list(scripts),
                "expr": expr,
                "probes": dict(probes or {}),
                "sentinel": sentinel,
            }
        ).encode("ascii")
    )
    completed = panel_harness.run_node(
        node,
        script,
        str(request),
        label="the diagnostics seam driver",
        run_timeout=panel_harness.NODE_TIMEOUT_SECONDS,
    )
    assert completed.returncode == 0, completed.stderr.strip()
    return json.loads(completed.stdout)


def _row(
    template: str,
    *,
    method: str = "GET",
    http: str = "200",
    status: str = "ok",
    pill: str = "pill-ok",
    blocked_by: str = "-",
    source: str = FROM_PROBE,
    detail: str | None = None,
) -> dict[str, Any]:
    """One synthetic fact row, shaped as the seam publishes it."""
    return {
        "template": template,
        "method": method,
        "http": http,
        "status": status,
        "pill": pill,
        "blocked_by": blocked_by,
        "source": source,
        "detail": detail,
    }


def _rows() -> list[dict[str, Any]]:
    """Four rows: a live probe, an unreachable one, a refusal and a health-read one."""
    return [
        _row("/api/health"),
        _row("/api/registry", http=UNREACHABLE, status=UNREACHABLE, pill="pill-idle"),
        _row(
            "/api/audit",
            http="501",
            status="not_implemented",
            pill="pill-pending",
            blocked_by="ITEM-9",
        ),
        _row(
            "/api/solve",
            method="POST",
            http=NOT_PROBED,
            status="live",
            source=FROM_HEALTH,
        ),
    ]


def _world(**overrides: Any) -> dict[str, Any]:
    """A synthetic ``data.world`` carrying the facts the panel prints."""
    world: dict[str, Any] = {
        "world": "masked-token-synthetic",
        "header_version": 14,
        "save_version": 51,
        "build_changelist": 4242,
        "body_offset": 77,
        "is_modded": False,
        "counts": {
            "objects": 100,
            "levels": 3,
            "nodes": 20,
            "unknown_classes": 2,
            "warnings": 1,
        },
        "unknown_classes": [],
        "contains_unmodeled_content": False,
    }
    world.update(overrides)
    return world


def _payload(**overrides: Any) -> dict[str, Any]:
    """The six-key payload plus the ``probes`` key, then the given keys replaced."""
    data: dict[str, Any] = {**panel_harness.null_payload(), "probes": _rows(), "world": _world()}
    data.update(overrides)
    return data


def _mount(tmp_path: Path, data: Mapping[str, Any]) -> Mapping[str, Any]:
    """Mount the panel and require that it mounted.

    Args:
        tmp_path: Scratch directory.
        data: The payload.

    Returns:
        The harness report.
    """
    report = panel_harness.mount(tmp_path, MOD, data)
    assert report["load_threw"] is None, report["load_threw"]
    assert report["threw"] is None, report["threw"]
    assert report["state"] == "mounted", report["state"]
    assert report["panel_id"] == PANEL_ID, report["panel_id"]
    return report


def _one(report: Mapping[str, Any], dom_id: str) -> Mapping[str, Any]:
    """The single node carrying ``dom_id``."""
    found = panel_harness.nodes_matching(report, {"id": dom_id})
    assert len(found) == 1, (dom_id, len(found))
    return found[0]


def _children(report: Mapping[str, Any], parent: Mapping[str, Any]) -> list[Mapping[str, Any]]:
    """The direct children of ``parent`` in document order."""
    return [row for row in report["nodes"] if row["parent"] == parent["index"]]


def _cells(report: Mapping[str, Any], row: Mapping[str, Any]) -> list[str]:
    """The text of each cell of one table row."""
    return [str(cell["text"]) for cell in _children(report, row)]


def _hidden(row: Mapping[str, Any]) -> bool:
    """Whether the node carries the hidden attribute."""
    return "hidden" in row["attributes"]


def _brace_body(text: str, header: str) -> str:
    """The brace-matched body of the first function whose header is ``header``."""
    start = text.index(header)
    opening = text.index("{", start)
    depth = 0
    for at in range(opening, len(text)):
        if text[at] == "{":
            depth += 1
        elif text[at] == "}":
            depth -= 1
            if depth == 0:
                return text[opening : at + 1]
    pytest.fail(f"no closing brace for {header}")


# ---------------------------------------------------------------------------
# a. The seam publishes the fact rows
# ---------------------------------------------------------------------------


def test_the_seam_publishes_one_fact_row_per_route(tmp_path: Path) -> None:
    """``panelData(probes).probes`` is one row per ``ROUTES`` row, in order, with eight keys."""
    seen = _seam(
        tmp_path,
        "return { routes: ROUTES.map(function (r) { return r.template; }),"
        " rows: panelData(PROBES).probes };",
        probes=SAMPLE_PROBES,
    )
    rows = seen["rows"]
    assert isinstance(rows, list)
    assert [row["template"] for row in rows] == seen["routes"]
    assert len(rows) > 1
    for row in rows:
        assert sorted(row) == sorted(ROW_KEYS), sorted(row)

    by_template = {row["template"]: row for row in rows}
    live = by_template["/api/health"]
    assert (live["http"], live["status"], live["pill"]) == ("200", "ok", "pill-ok")
    assert (live["blocked_by"], live["source"], live["detail"]) == ("-", FROM_PROBE, None)

    refused = by_template["/api/world"]
    assert (refused["http"], refused["status"], refused["pill"]) == (
        "503",
        "unavailable",
        "pill-warn",
    )
    assert refused["blocked_by"] == "ITEM-7"
    assert refused["detail"] == "no world is loaded"

    dead = by_template["/api/registry"]
    assert (dead["http"], dead["status"], dead["pill"]) == (UNREACHABLE, UNREACHABLE, "pill-idle")
    assert dead["source"] == FROM_PROBE

    assert by_template["/api/advice"]["detail"] is None, "a non-string detail is null"

    named = by_template["/api/advice/<id>/derivation"]
    assert (named["http"], named["status"], named["source"]) == (NOT_PROBED, "live", FROM_HEALTH)
    pending_row = by_template["/api/solve"]
    assert (pending_row["status"], pending_row["pill"]) == ("not_implemented", "pill-pending")

    unasked = by_template["/api/audit"]
    assert (unasked["http"], unasked["status"], unasked["source"]) == (
        NOT_PROBED,
        "unknown",
        FROM_HEALTH,
    )


def test_an_empty_probe_set_yields_every_row_not_probed(tmp_path: Path) -> None:
    """``panelData({})`` does not throw and reads every route as not probed."""
    rows = _seam(tmp_path, "return panelData({}).probes;")
    assert isinstance(rows, list)
    assert len(rows) > 1
    for row in rows:
        assert (row["http"], row["source"], row["status"]) == (NOT_PROBED, FROM_HEALTH, "unknown")
        assert (row["blocked_by"], row["detail"]) == ("-", None)


# ---------------------------------------------------------------------------
# b. The panel renders the rows and the world
# ---------------------------------------------------------------------------


def test_the_panel_renders_one_endpoint_row_per_fact_row(tmp_path: Path) -> None:
    """Six columns per row, in the seam's order, from ``data.probes`` alone."""
    report = _mount(tmp_path, _payload())
    heads = [row["text"] for row in report["nodes"] if row["tag"] == "TH" and row["id"] == ""]
    assert heads[: len(ENDPOINT_COLUMNS)] == list(ENDPOINT_COLUMNS), heads

    body = _one(report, "endpoint-rows")
    table_rows = _children(report, body)
    assert len(table_rows) == len(_rows())
    expected = [
        ["/api/health", "GET", "200", "ok", "-", FROM_PROBE],
        ["/api/registry", "GET", UNREACHABLE, UNREACHABLE, "-", FROM_PROBE],
        ["/api/audit", "GET", "501", "not_implemented", "ITEM-9", FROM_PROBE],
        ["/api/solve", "POST", NOT_PROBED, "live", "-", FROM_HEALTH],
    ]
    assert [_cells(report, row) for row in table_rows] == expected

    status_cell = _children(report, table_rows[2])[3]
    pill = _children(report, status_cell)[0]
    assert pill["class"] == "pill pill-pending", pill["class"]


def test_the_note_counts_follow_the_rows(tmp_path: Path) -> None:
    """The note sentence's three numbers are computed from the rows handed in."""
    note = _one(_mount(tmp_path, _payload()), "probe-note")
    assert note["text"] == (
        "3 of 4 routes answered a direct GET from this page; the remaining 1 report the "
        "liveness /api/health publishes for them. 1 have no layer beneath them yet."
    ), note["text"]

    fewer = _payload(probes=[_row("/api/health", source=FROM_HEALTH, http=NOT_PROBED)])
    other = _one(_mount(tmp_path, fewer), "probe-note")
    assert other["text"] == (
        "0 of 1 routes answered a direct GET from this page; the remaining 1 report the "
        "liveness /api/health publishes for them. 0 have no layer beneath them yet."
    ), other["text"]


def test_the_panel_renders_the_world_facts_counts_and_unmodelled_note(tmp_path: Path) -> None:
    """The masked token, five scalars, five counts and the note read ``data.world``."""
    report = _mount(tmp_path, _payload())
    assert _one(report, "world-note")["text"] == "200 - parsed and serialized by an allow-list"

    facts = _children(report, _one(report, "world-facts"))
    pairs = [[str(part["text"]) for part in _children(report, fact)] for fact in facts]
    assert pairs == [
        ["world token (masked)", "masked-token-synthetic"],
        ["header version", "14"],
        ["save version", "51"],
        ["build changelist", "4242"],
        ["body offset", "77"],
        ["modded", "false"],
    ], pairs

    counted = [_cells(report, row) for row in _children(report, _one(report, "count-rows"))]
    assert counted == [
        ["object records", "100"],
        ["levels", "3"],
        ["resource nodes", "20"],
        ["unmodeled classes", "2"],
        ["load warnings", "1"],
    ], counted
    count_cells = [
        _children(report, row)[1] for row in _children(report, _one(report, "count-rows"))
    ]
    assert {cell["class"] for cell in count_cells} == {"count"}
    assert not _hidden(_one(report, "count-scroller"))
    assert not _hidden(_one(report, "count-table"))
    assert _one(report, "unmodeled-list")["text"] == ""
    assert _hidden(_one(report, "unmodeled-list"))

    listed = _mount(tmp_path, _payload(world=_world(unknown_classes=["/Mod/A.A_C", "/Mod/B.B_C"])))
    assert _one(listed, "unmodeled-note")["text"] == (
        f"2 class path(s) this build does not model - {POINTER}"
    )
    flagged = _mount(tmp_path, _payload(world=_world(contains_unmodeled_content=True)))
    assert _one(flagged, "unmodeled-note")["text"] == (
        f"this world carries content this build does not model - {POINTER}"
    )
    quiet = _one(report, "unmodeled-note")["text"]
    assert quiet == (
        "no class path is listed here - the Unmodelled content panel below says whether "
        "this save was checked"
    ), quiet


def test_a_refused_world_renders_the_refusal_detail_from_its_row(tmp_path: Path) -> None:
    """With no world, the note is the world row's code and detail, not a guess."""
    rows = [_row("/api/world", http="503", status="unavailable", detail="no world is loaded")]
    report = _mount(tmp_path, _payload(probes=rows, world=None))
    assert _one(report, "world-note")["text"] == "503 - no world is loaded"


# ---------------------------------------------------------------------------
# c. A failing page still mounts
# ---------------------------------------------------------------------------


def test_every_probe_failing_renders_the_refusal_text(tmp_path: Path) -> None:
    """Every row unreachable and no world: mounted, the refusal line, a hidden scroller."""
    dead = [
        _row(
            row["template"],
            method=row["method"],
            http=UNREACHABLE,
            status=UNREACHABLE,
            pill="pill-idle",
        )
        for row in _rows()
    ] + [_row("/api/world", http=UNREACHABLE, status=UNREACHABLE, pill="pill-idle")]
    report = _mount(tmp_path, _payload(probes=dead, world=None))
    assert _one(report, "world-note")["text"] == "unreachable - /api/world did not answer"
    assert _one(report, "unmodeled-note")["text"] == "no world loaded"
    assert _hidden(_one(report, "count-scroller"))
    assert _hidden(_one(report, "count-table"))
    assert _children(report, _one(report, "world-facts")) == []
    assert _children(report, _one(report, "count-rows")) == []


def test_an_all_null_payload_mounts_and_says_no_probe_result(tmp_path: Path) -> None:
    """``null_payload()`` carries no ``probes`` key; the panel says so and does not throw."""
    report = _mount(tmp_path, panel_harness.null_payload())
    assert NO_PROBE_TEXT in str(report["nodes"][0]["text"])
    assert _children(report, _one(report, "endpoint-rows")) == []
    assert _one(report, "world-note")["text"] == "unreachable - /api/world did not answer"


@pytest.mark.parametrize("bad", [None, "rows", 3, {"template": "/x"}])
def test_a_probes_value_that_is_not_a_list_says_no_probe_result(
    tmp_path: Path, bad: object
) -> None:
    """A ``probes`` key of any non-list shape is the same refusal, never a throw."""
    report = _mount(tmp_path, _payload(probes=bad))
    assert NO_PROBE_TEXT in str(report["nodes"][0]["text"])


# ---------------------------------------------------------------------------
# d. The reading line is removed where the seam creates a section
# ---------------------------------------------------------------------------


def test_the_seam_removes_the_reading_line_where_it_creates_a_section() -> None:
    """``panelSection`` names ``PANEL_SENTINEL`` and calls ``removeChild``."""
    code = code_only(read_module(SEAM))
    body = _brace_body(code, "function panelSection(")
    assert "PANEL_SENTINEL" in body, body
    assert "removeChild" in body, body
    assert f'var PANEL_SENTINEL = "{SENTINEL_ID}";' in code


def test_the_first_section_removes_the_reading_line(tmp_path: Path) -> None:
    """After the first ``panelSection`` call the line is no child of the host."""
    seen = _seam(
        tmp_path,
        'var host = document.getElementById("panels");'
        ' var reading = document.getElementById("panels-reading");'
        " var before = host.childNodes.indexOf(reading) >= 0;"
        ' panelSection("one");'
        " var afterFirst = host.childNodes.indexOf(reading) >= 0;"
        " var threw = null;"
        ' try { panelSection("two"); } catch (failure) { threw = String(failure.message); }'
        " return { before: before, afterFirst: afterFirst, threw: threw,"
        " ids: host.childNodes.map(function (n) { return n.id; }) };",
    )
    assert seen["before"] is True
    assert seen["afterFirst"] is False
    assert seen["threw"] is None
    assert seen["ids"] == ["panel-one", "panel-two"], seen["ids"]


def test_an_absent_reading_line_does_not_stop_a_mount(tmp_path: Path) -> None:
    """A host with no reading line still mounts every panel, none failed."""
    seen = _seam(
        tmp_path,
        'registerPanel("a", function (root) { root.appendChild(document.createElement("p")); });'
        'registerPanel("b", function (root) { root.appendChild(document.createElement("p")); });'
        'registerPanel("c", function (root) { root.appendChild(document.createElement("p")); });'
        " mountPanels({});"
        " return ['a', 'b', 'c'].map(function (id) {"
        '   return document.getElementById("panel-" + id).getAttribute("data-panel-state"); });',
        sentinel=False,
    )
    assert seen == ["mounted", "mounted", "mounted"], seen


# ---------------------------------------------------------------------------
# d2. The page holds no section above the panel host
# ---------------------------------------------------------------------------


def _markup() -> str:
    """``index.html`` with its comments removed, decoded strictly as ASCII."""
    return _HTML_COMMENT.sub(" ", read_module(INDEX))


def test_the_page_holds_no_section_between_the_header_and_the_panel_host() -> None:
    """No ``<section``, no ``<table`` and none of the nine ids: the page is one roster."""
    markup = _markup()
    assert "<section" not in markup, "a section sits in the page markup"
    assert "<table" not in markup, "a table sits in the page markup"
    leftover = tuple(dom_id for dom_id in PANEL_IDS if f'id="{dom_id}"' in markup)
    assert leftover == (), leftover
    missing = tuple(dom_id for dom_id in KEPT_IDS if f'id="{dom_id}"' not in markup)
    assert missing == (), missing

    between = markup[markup.index("</header>") : markup.index(_HOST_OPEN)]
    assert re.sub(r"\s+", "", between) == "</header><main>", between


def test_the_host_ships_one_non_heading_reading_line() -> None:
    """``<div id="panels">`` holds exactly the reading line and no heading."""
    markup = _markup()
    start = markup.index(_HOST_OPEN) + len(_HOST_OPEN)
    inner = markup[start : markup.index("</div>", start)].strip()
    assert inner == f'<p class="note" id="{SENTINEL_ID}">reading ...</p>', inner
    assert re.search(r"<h[1-6]", inner) is None, inner


def test_the_page_comment_says_the_slot_is_reserved_by_that_one_line() -> None:
    """The host's comment no longer says it is empty at rest."""
    raw = read_module(INDEX)
    assert "EMPTY AT REST" not in raw, "the host comment still says the host is empty at rest"
    comments = " ".join(" ".join(_HTML_COMMENT.findall(raw)).split()).lower()
    assert "reserved by that one line" in comments, comments


def test_the_seam_script_holds_no_diagnostic_renderer() -> None:
    """Comment-stripped ``app.js`` holds none of the names that moved here."""
    code = code_only(read_module(SEAM))
    present = tuple(name for name in MOVED_NAMES if name in code)
    assert present == (), present
    panel = code_only(read_module(MOD))
    absent = tuple(name for name in ("COUNT_LABELS", "WORLD_SCALARS") if name not in panel)
    assert absent == (), "the tables left the seam and must live in the panel"


def test_the_diagnostics_tag_is_first_after_the_seam() -> None:
    """``panel_diagnostics.js`` is the first script after ``app.js`` in the page."""
    sources = _SCRIPT_TAG.findall(_markup())
    assert sources[:2] == [SEAM, MOD], sources[:3]
    assert sources.count(MOD) == 1


def _page_order(tmp_path: Path, markup: str) -> Any:
    """Mount the page's panels in the tag order of ``markup``, in a copy of the web dir.

    Args:
        tmp_path: Scratch directory.
        markup: The ``index.html`` text to place in the copy.

    Returns:
        The host's child ids and their ``data-panel-state`` markers, in order.
    """
    copy = tmp_path / f"web_{next(_RUN_COUNTER)}"
    shutil.copytree(panel_harness.WEB_DIR, copy)
    (copy / INDEX).write_bytes(markup.encode("ascii"))
    scripts = _SCRIPT_TAG.findall(_HTML_COMMENT.sub(" ", markup))
    assert scripts[0] == SEAM, scripts
    return _seam(
        tmp_path,
        "mountPanels({});"
        ' var host = document.getElementById("panels");'
        " return { ids: host.childNodes.map(function (n) { return n.id; }),"
        " states: host.childNodes.map(function (n) {"
        '   return n.getAttribute("data-panel-state"); }) };',
        web_dir=copy,
        scripts=scripts[1:],
    )


def test_swapping_two_script_tags_changes_the_section_order_and_nothing_else(
    tmp_path: Path,
) -> None:
    """Swap the diagnostics and advice tags: their sections swap, every other one holds."""
    markup = read_module(INDEX)
    first = f'<script src="{MOD}" defer></script>'
    second = '<script src="panel_advice.js" defer></script>'
    assert markup.count(first) == 1
    assert markup.count(second) == 1
    marker = "\x00swap\x00"
    swapped = markup.replace(first, marker).replace(second, first).replace(marker, second)
    assert swapped != markup, "the swap did not change the page, so this arm would grade nothing"

    base = _page_order(tmp_path, markup)
    moved = _page_order(tmp_path, swapped)
    assert base["ids"][:2] == ["panel-diagnostics", "panel-advice"], base["ids"]
    assert moved["ids"][:2] == ["panel-advice", "panel-diagnostics"], moved["ids"]
    assert moved["ids"][2:] == base["ids"][2:]
    assert moved["states"][0] == base["states"][1]
    assert moved["states"][1] == base["states"][0]
    assert moved["states"][2:] == base["states"][2:]
    assert set(base["states"]) == {"mounted"}, base["states"]


# ---------------------------------------------------------------------------
# e. The module's own shape
# ---------------------------------------------------------------------------

_ID_LITERAL: Final = re.compile(r'\.id\s*=\s*"([^"]+)"')
_ENVELOPE_READ: Final = re.compile(r"\b(?:body|refusal)\.")


def test_the_panel_builds_every_diagnostic_id_by_literal_assignment() -> None:
    """Exactly twelve ``.id = "<literal>"`` assignments: nine ids and three headings."""
    found = _ID_LITERAL.findall(code_only(read_module(MOD)))
    assert len(found) == len(PANEL_IDS) + len(HEADING_IDS), found
    assert sorted(found) == sorted((*PANEL_IDS, *HEADING_IDS)), sorted(found)


def test_the_panel_reads_no_refusal_envelope() -> None:
    """No ``body.`` or ``refusal.`` member read: the panel is handed reduced facts."""
    code = code_only(read_module(MOD))
    assert _ENVELOPE_READ.search(code) is None, _ENVELOPE_READ.search(code)


def test_the_envelope_detector_fires_on_a_planted_read() -> None:
    """The detector above is proved able to see both spellings it forbids."""
    assert _ENVELOPE_READ.search("x = body.status;") is not None
    assert _ENVELOPE_READ.search("x = refusal.detail;") is not None
    assert _ENVELOPE_READ.search("tbody.appendChild(row);") is None


def test_the_panel_types_no_blocking_item_id() -> None:
    """No value of ``pending.BLOCKERS`` appears in the module: the id is read, never typed."""
    code = code_only(read_module(MOD))
    values = tuple(pending.BLOCKERS.values())
    assert values, "the blocker table is empty, so this arm would grade nothing"
    typed = tuple(value for value in values if value in code)
    assert typed == (), typed


def test_the_module_registers_one_panel_under_its_id() -> None:
    """One ``registerPanel("diagnostics", ...)`` call, in code."""
    code = code_only(read_module(MOD))
    assert code.count("registerPanel(") == 1
    assert f'registerPanel("{PANEL_ID}"' in code


#: The one class the panel sets on both of its group sections, and the stylesheet rule's selector.
GROUP_CLASS: Final = "diag-group"
GROUP_SELECTOR: Final = f".{GROUP_CLASS} + .{GROUP_CLASS}"

#: The sections the module builds: the Endpoints group and the World group.
GROUP_COUNT: Final = 2

#: The sibling-section selector the UI audit proposed. It would reach the Warnings panel too.
UNSCOPED_SIBLINGS: Final = re.compile(r"\bsection\s*\+\s*section\b")

#: Room the second group needs above it, in px at the 16px root: 20 to 28 per the re-audit.
GAP_REM_RANGE: Final = (20 / 16, 28 / 16)


def _sheet_rules() -> list[tuple[tuple[str, ...], dict[str, str], str]]:
    """Every rule of the shipped stylesheet, comments stripped, as ``parse_rules`` returns them."""
    return parse_rules(panel_harness.WEB_DIR.joinpath("app.css").read_bytes().decode("ascii"))


def _rem(value: str | None) -> float:
    """A ``<n>rem`` length as a number; a missing or non-rem value fails the arm by name."""
    assert value is not None, "the declaration is absent"
    match = re.fullmatch(r"(\d*\.?\d+)rem", value)
    assert match is not None, f"not a rem length: {value!r}"
    return float(match.group(1))


def test_the_two_groups_are_spaced_by_a_scoped_adjacent_sibling_rule() -> None:
    """CS-1439 repair: the Endpoints and World groups sit 20-28px apart, by one scoped rule.

    A static arm reads the rule, not the computed style; the live re-audit owns the pixels.
    The rule is keyed on the class the module sets, in the sheet's own rem scale, and it
    states the same top margin ``.panel`` gives a panel.
    """
    rules = _sheet_rules()
    matching = [
        declared
        for selectors, declared, within in rules
        if within == "" and GROUP_SELECTOR in selectors
    ]
    assert len(matching) == 1, GROUP_SELECTOR
    top = _rem(matching[0].get("margin-top"))
    low, high = GAP_REM_RANGE
    assert low <= top <= high, (top, GAP_REM_RANGE)
    panel = [d["margin"] for s, d, w in rules if w == "" and ".panel" in s and "margin" in d]
    assert panel, "no .panel margin to compare against"
    assert _rem(panel[-1].split()[0]) == top, (panel[-1], top)


def test_the_module_sets_the_group_class_on_exactly_its_two_sections() -> None:
    """Both ``section`` elements the module creates carry the class, and nothing else does."""
    code = code_only(read_module(MOD))
    sections = code.count('document.createElement("section")')
    assigned = code.count(f'group.className = "{GROUP_CLASS}";')
    assert sections == GROUP_COUNT, sections
    assert assigned == GROUP_COUNT, assigned
    assert code.count(GROUP_CLASS) == GROUP_COUNT, code.count(GROUP_CLASS)


def test_no_rule_spaces_sections_by_sibling_position_alone() -> None:
    """The unscoped ``section + section`` form is absent: it would also reach Warnings groups."""
    leaks = [
        selector
        for selectors, _declared, _within in _sheet_rules()
        for selector in selectors
        if UNSCOPED_SIBLINGS.search(selector)
    ]
    assert leaks == [], leaks
    assert UNSCOPED_SIBLINGS.search(".panel > section + section") is not None


def test_the_scoped_rule_names_only_the_group_class_on_both_sides() -> None:
    """Every rule that joins siblings through the group class names it on both sides."""
    joined = [
        selector
        for selectors, _declared, _within in _sheet_rules()
        for selector in selectors
        if GROUP_CLASS in selector
    ]
    assert joined == [GROUP_SELECTOR], joined
