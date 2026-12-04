"use strict";

/*
  CS-1439 - the Diagnostics panel. It renders the two sections app.js used to
  write into static markup: ENDPOINTS, one row per route this surface publishes
  with what it answers today, and WORLD, what the save layer parsed - the masked
  token, five header facts, five counts and the line that points at the
  Unmodelled content panel. With both here, the page's section order is one
  roster: the order of the script tags, and nothing sits above the panel host.

  IT READS TWO KEYS AND NOTHING ELSE. data.probes is one fact row per route, in
  the order of the page's route table, published by the seam (app.js probeRows);
  data.world is the /api/world body or null. THE ROWS EXIST BECAUSE A PANEL
  HANDED ONLY data.health COULD NOT SHOW THESE COLUMNS: the reduced bodies drop
  the HTTP code, the status word, the blocking item and the detail, and the
  panel may not fetch for itself. THIS FILE NEVER OPENS AN ENVELOPE: it is handed
  the facts already read, so it holds no member read of a response and no copy of
  a blocking item's id - an id typed here would render the same characters
  whether or not the server agreed, which is a column that cannot go wrong and
  therefore cannot be right either.

  EVERY VALUE IS TEXT. Each cell is built with createElement and filled with
  textContent, so a detail line, a class path or a token renders as characters
  whatever it holds. There is no innerHTML anywhere in this file.

  A FAILING PAGE STILL MOUNTS. No row list says so in one line; every probe
  unreachable says so in the Endpoints note and the World note, and the count
  table stays hidden. Scroller tab stops are not set here: app.js derives them
  from measured overflow on every repaint and on resize, and reads only the
  data-scroll-label this file declares.

  WRAPPED IN AN IIFE so nothing here lands in the page's shared global scope.
*/
(function () {
  var DASH = "-";
  var UNREACHABLE = "unreachable";
  var FROM_PROBE = "probed";
  var PENDING_WORD = "not_implemented";
  var WORLD_TEMPLATE = "/api/world";
  var NO_PROBE_LINE = "no probe result was handed to this panel";
  var WORLD_SILENT = "/api/world did not answer";

  /* The status pill classes the stylesheet knows; anything else reads idle. */
  var PILL_CLASSES = ["pill-ok", "pill-pending", "pill-warn", "pill-bad", "pill-idle"];

  /* The six columns of the endpoint table, in order. */
  var ENDPOINT_COLUMNS = ["Route", "Method", "HTTP", "Status", "Blocked by", "Read from"];

  /* The five collections /api/world counts rather than lists, and their labels. */
  var COUNT_LABELS = [
    ["objects", "object records"],
    ["levels", "levels"],
    ["nodes", "resource nodes"],
    ["unknown_classes", "unmodeled classes"],
    ["warnings", "load warnings"]
  ];

  /* The scalar header facts, in the order the response carries them. */
  var WORLD_SCALARS = [
    ["header_version", "header version"],
    ["save_version", "save version"],
    ["build_changelist", "build changelist"],
    ["body_offset", "body offset"],
    ["is_modded", "modded"]
  ];

  var UNMODELLED_POINTER =
    "the Unmodelled content panel below lists each one, with the save it was first read in";

  function el(tag, className, text) {
    /* One element, built with createElement and filled with textContent. */
    var node = document.createElement(tag);
    if (className) {
      node.className = className;
    }
    if (text !== null && text !== undefined) {
      node.textContent = String(text);
    }
    return node;
  }

  function isArray(value) {
    /* Array.isArray, spelled out so a non-array payload is a branch. */
    return Object.prototype.toString.call(value) === "[object Array]";
  }

  function isObject(value) {
    /* A plain JSON object: not null, not an array. */
    return value !== null && typeof value === "object" && !isArray(value);
  }

  function setHidden(node, hidden) {
    /*
      The property AND the attribute. A browser reflects one into the other, so
      writing both costs nothing there; the stand-in the tests mount under keeps
      them apart and reports attributes only, so the attribute is what makes the
      hidden state something a reader of the tree can see.
    */
    node.hidden = hidden;
    if (hidden) {
      node.setAttribute("hidden", "");
    } else {
      node.removeAttribute("hidden");
    }
  }

  function headRow(labels, countedColumn) {
    /* A header row of scope=col cells; the column at countedColumn is numeric. */
    var head = document.createElement("thead");
    var row = document.createElement("tr");
    for (var index = 0; index < labels.length; index += 1) {
      var header = el("th", index === countedColumn ? "count" : null, labels[index]);
      header.setAttribute("scope", "col");
      row.appendChild(header);
    }
    head.appendChild(row);
    return head;
  }

  function text(value, fallback) {
    /* A string as it is, anything else as the fallback. */
    return typeof value === "string" ? value : fallback;
  }

  function normalise(row) {
    /*
      One fact row with every column a string, so a malformed row prints dashes
      and an unreachable word rather than "undefined". A row the seam built is
      returned unchanged in substance; this only closes the hole a bad one opens.
    */
    var given = isObject(row) ? row : {};
    var pill = PILL_CLASSES.indexOf(given["pill"]) >= 0 ? given["pill"] : "pill-idle";
    return {
      template: text(given["template"], DASH),
      method: text(given["method"], DASH),
      http: text(given["http"], DASH),
      status: text(given["status"], DASH),
      pill: pill,
      blocked_by: text(given["blocked_by"], DASH),
      source: text(given["source"], DASH),
      detail: text(given["detail"], "")
    };
  }

  function endpointRow(raw) {
    /* One route: template, verb, code, status pill, blocking item, source. */
    var record = normalise(raw);
    var row = document.createElement("tr");
    row.appendChild(el("td", "route", record.template));
    row.appendChild(el("td", "route", record.method));
    row.appendChild(el("td", "route", record.http));

    var statusCell = document.createElement("td");
    statusCell.appendChild(el("span", "pill " + record.pill, record.status));
    row.appendChild(statusCell);

    var blockedCell = document.createElement("td");
    blockedCell.className = "route";
    /* The blocking item, rendered as text: it is read off the wire by the seam. */
    blockedCell.textContent = record.blocked_by;
    row.appendChild(blockedCell);

    row.appendChild(el("td", "dim", record.source));
    return row;
  }

  function endpointNote(rows) {
    /* The sentence the page has always printed, its three numbers from the rows. */
    var probed = 0;
    var pending = 0;
    for (var index = 0; index < rows.length; index += 1) {
      var record = normalise(rows[index]);
      if (record.source === FROM_PROBE) {
        probed += 1;
      }
      if (record.status === PENDING_WORD) {
        pending += 1;
      }
    }
    return (
      probed +
      " of " +
      rows.length +
      " routes answered a direct GET from this page; the remaining " +
      (rows.length - probed) +
      " report the liveness /api/health publishes for them. " +
      pending +
      " have no layer beneath them yet."
    );
  }

  function endpointsSection(rows) {
    /* The Endpoints group: heading, lede, note and the six-column table. */
    var group = document.createElement("section");
    group.className = "diag-group";
    var heading = el("h2", null, "Endpoints");
    heading.id = "h-endpoints";
    group.setAttribute("aria-labelledby", "h-endpoints");
    group.appendChild(heading);
    group.appendChild(
      el(
        "p",
        "lede",
        "Every route this surface publishes, and what it answers today. A route with no" +
          " layer beneath it says so and names the open item that would build it. That is" +
          " the skeleton working, not a gap."
      )
    );

    var note = el("p", "note", null);
    note.id = "probe-note";
    group.appendChild(note);

    var rowsHost = document.createElement("tbody");
    rowsHost.id = "endpoint-rows";
    if (rows === null) {
      note.textContent = NO_PROBE_LINE;
    } else {
      note.textContent = endpointNote(rows);
      for (var index = 0; index < rows.length; index += 1) {
        rowsHost.appendChild(endpointRow(rows[index]));
      }
    }

    var grid = document.createElement("table");
    grid.appendChild(headRow(ENDPOINT_COLUMNS, -1));
    grid.appendChild(rowsHost);
    var box = el("div", "scroll-x", null);
    box.setAttribute("data-scroll-label", "Endpoint routes");
    box.appendChild(grid);
    group.appendChild(box);
    return group;
  }

  function fact(label, value) {
    /* One definition-list entry: a term and its value, both text. */
    var cell = document.createElement("div");
    cell.appendChild(el("dt", null, label));
    cell.appendChild(el("dd", null, value));
    return cell;
  }

  function worldRefusal(rows) {
    /*
      "<code> - <line>" for a world that did not arrive: the code and detail of
      the /api/world row the seam published, or the unreachable defaults where
      there is none. A world that cannot be read is said so, never guessed at.
    */
    var code = UNREACHABLE;
    var line = WORLD_SILENT;
    if (rows !== null) {
      for (var index = 0; index < rows.length; index += 1) {
        var record = normalise(rows[index]);
        if (record.template === WORLD_TEMPLATE) {
          code = record.http === DASH ? UNREACHABLE : record.http;
          line = record.detail ? record.detail : WORLD_SILENT;
          break;
        }
      }
    }
    return code + " - " + line;
  }

  function unmodelledLine(world) {
    /*
      The list lives in the Unmodelled content panel, so this line keeps the
      number and says where the list is. It claims nothing about whether the
      save was checked: that is the panel's, from the body's own report.
    */
    var unknown = isArray(world["unknown_classes"]) ? world["unknown_classes"] : [];
    if (unknown.length) {
      return unknown.length + " class path(s) this build does not model - " + UNMODELLED_POINTER;
    }
    if (world["contains_unmodeled_content"]) {
      return "this world carries content this build does not model - " + UNMODELLED_POINTER;
    }
    return (
      "no class path is listed here - the Unmodelled content panel below says whether" +
      " this save was checked"
    );
  }

  function worldSection(world, rows) {
    /* The World group: heading, note, facts, the counts table and the unmodelled note. */
    var group = document.createElement("section");
    group.className = "diag-group";
    var heading = el("h2", null, "World");
    heading.id = "h-world";
    group.setAttribute("aria-labelledby", "h-world");
    group.appendChild(heading);
    group.appendChild(
      el(
        "p",
        "lede",
        "What the save layer parsed, identified by a one-way digest. The token itself is" +
          " personal data and never crosses this wire."
      )
    );

    var note = el("p", "note", null);
    note.id = "world-note";
    group.appendChild(note);

    var facts = el("dl", "facts", null);
    facts.id = "world-facts";
    group.appendChild(facts);

    var countRows = document.createElement("tbody");
    countRows.id = "count-rows";
    var grid = document.createElement("table");
    grid.id = "count-table";
    grid.appendChild(headRow(["Counted", "Total"], 1));
    grid.appendChild(countRows);
    var box = el("div", "scroll-x", null);
    box.id = "count-scroller";
    box.setAttribute("data-scroll-label", "World counts");
    box.appendChild(grid);
    setHidden(grid, true);
    setHidden(box, true);
    group.appendChild(box);

    var sub = el("h3", null, "Unmodeled classes");
    sub.id = "h-unmodeled";
    group.appendChild(sub);
    var listNote = el("p", "note", null);
    listNote.id = "unmodeled-note";
    group.appendChild(listNote);
    var list = el("ul", "paths", null);
    list.id = "unmodeled-list";
    setHidden(list, true);
    group.appendChild(list);

    if (world === null) {
      note.textContent = worldRefusal(rows);
      listNote.textContent = "no world loaded";
      return group;
    }

    note.textContent = "200 - parsed and serialized by an allow-list";
    facts.appendChild(fact("world token (masked)", world["world"]));
    for (var s = 0; s < WORLD_SCALARS.length; s += 1) {
      facts.appendChild(fact(WORLD_SCALARS[s][1], world[WORLD_SCALARS[s][0]]));
    }

    var counts = isObject(world["counts"]) ? world["counts"] : {};
    setHidden(grid, false);
    setHidden(box, false);
    for (var c = 0; c < COUNT_LABELS.length; c += 1) {
      var countRow = document.createElement("tr");
      countRow.appendChild(el("td", null, COUNT_LABELS[c][1]));
      countRow.appendChild(el("td", "count", counts[COUNT_LABELS[c][0]]));
      countRows.appendChild(countRow);
    }
    listNote.textContent = unmodelledLine(world);
    return group;
  }

  registerPanel("diagnostics", function mountDiagnostics(root, data) {
    /*
      data.probes is the seam's fact rows, or absent where nothing was handed
      over; data.world is the /api/world body or null. A probes value that is not
      a list is the same absence - the panel says so and mounts anyway.
    */
    var probes = data ? data["probes"] : null;
    var rows = isArray(probes) ? probes : null;
    var world = data && isObject(data["world"]) ? data["world"] : null;
    root.appendChild(endpointsSection(rows));
    root.appendChild(worldSection(world, rows));
  });
})();
