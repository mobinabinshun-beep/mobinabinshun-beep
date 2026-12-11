(function () {
  "use strict";
  const allowedEntries = new Set(["./main/index.html", "./emergency/emergency-demo.html"]);
  const list = document.getElementById("pack-list");
  const status = document.getElementById("hub-status");
  if (!list || !status) return;

  function addText(parent, tag, className, value) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    node.textContent = String(value == null ? "" : value);
    parent.appendChild(node);
    return node;
  }

  function addPack(pack, fallback) {
    const card = document.createElement("article");
    card.className = "pack-card";
    addText(card, "p", "pack-kicker", pack.line || fallback.line);
    addText(card, "h2", "", pack.name || fallback.name);
    addText(card, "p", "pack-description", pack.description || fallback.description);

    const facts = document.createElement("dl");
    facts.className = "facts";
    const rows = [
      ["Version", pack.version || "Not reported"],
      ["Pack commit", pack.packCommit || "Not reported"],
      ["Machine QA", pack.machineQaStatus || "PENDING"],
      ["Human QA", pack.humanQaStatus || "PENDING"],
      ["Release", pack.releaseStatus || "QA ONLY"]
    ];
    for (const [label, value] of rows) {
      const row = document.createElement("div");
      addText(row, "dt", "", label);
      addText(row, "dd", "", value);
      facts.appendChild(row);
    }
    card.appendChild(facts);

    const entry = String(pack.entry || "");
    if (allowedEntries.has(entry)) {
      const link = document.createElement("a");
      link.className = "open-pack";
      link.href = entry;
      link.textContent = fallback.action;
      card.appendChild(link);
    } else {
      addText(card, "p", "error", "This pack has no approved tester route.");
    }
    return card;
  }

  fetch("./pack-registry.json", { cache: "no-store", credentials: "same-origin" })
    .then(response => {
      if (!response.ok) throw new Error("Pack registry is unavailable (" + response.status + ").");
      return response.json();
    })
    .then(registry => {
      if (registry.schemaVersion !== "NUGS-DUAL-PACK/1.0" ||
          registry.runtimePolicy !== "FULL_PAGE_NAVIGATION_ONE_ACTIVE_RUNTIME" ||
          !registry.packs || !registry.packs.main || !registry.packs.emergency) {
        throw new Error("Pack registry identity or runtime policy is invalid.");
      }
      list.replaceChildren(
        addPack(registry.packs.main, {
          line: "MAIN · LINE 3",
          name: "Main Live-Pack",
          description: "Primary N.U Studio test environment.",
          action: "OPEN MAIN LIVE-PACK"
        }),
        addPack(registry.packs.emergency, {
          line: "EMERGENCY · LINE 2",
          name: "Emergency Live-Pack",
          description: "Independent Emergency test environment.",
          action: "OPEN EMERGENCY LIVE-PACK"
        })
      );
      list.setAttribute("aria-busy", "false");
      status.textContent = "Registry verified · " + registry.registryId;
    })
    .catch(error => {
      list.replaceChildren();
      addText(list, "p", "error", error.message || "Pack registry verification failed.");
      list.setAttribute("aria-busy", "false");
      status.textContent = "Pack selection unavailable";
    });
})();
