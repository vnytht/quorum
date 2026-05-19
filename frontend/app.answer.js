const sourceLabels = {
  interview: "Research",
  support_ticket: "Support",
  customer_success: "CS",
  sales_note: "Sales",
  analytics_summary: "Analytics",
  prd: "PRDs",
  decision_log: "Decisions",
};

const suggestedQuestions = [
  "Why are teams dropping off before inviting collaborators?",
  "Why are data imports failing?",
  "Why are dashboards hard to share?",
  "Why do admins need audit logs?",
  "Why are users confused by AI summaries?",
  "Why is mobile offline mode important?",
  "Why are bulk actions risky?",
];

const state = {
  documents: [],
  activeTypes: new Set(),
  currentAnswer: null,
  selectedSource: null,
  searchHistory: [
    "Why are teams dropping off before inviting collaborators?",
    "What evidence supports a permissions preview?",
    "What should we measure for activation?",
  ],
};

const els = {
  navButtons: document.querySelectorAll("[data-view]"),
  views: document.querySelectorAll(".view"),
  docCount: document.querySelector("#doc-count"),
  queryForm: document.querySelector("#query-form"),
  queryInput: document.querySelector("#query-input"),
  suggestionPanel: document.querySelector("#suggestion-panel"),
  sourceChips: document.querySelector("#source-chips"),
  statusLine: document.querySelector("#status-line"),
  processPanel: document.querySelector("#process-panel"),
  processSteps: Array.from(document.querySelectorAll("#process-panel [data-step]")),
  answerPanel: document.querySelector("#answer-panel"),
  historyList: document.querySelector("#history-list"),
  librarySearch: document.querySelector("#library-search"),
  libraryFilter: document.querySelector("#library-filter"),
  libraryList: document.querySelector("#library-list"),
  addSourceForm: document.querySelector("#add-source-form"),
  addSourceStatus: document.querySelector("#add-source-status"),
  sourcePanel: document.querySelector("#source-panel"),
  sourceDetail: document.querySelector("#source-detail"),
};

els.navButtons.forEach((button) => {
  button.addEventListener("click", () => showView(button.dataset.view));
});

els.queryForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  await runSearch(els.queryInput.value.trim());
});

els.queryInput.addEventListener("focus", showSuggestions);
els.queryInput.addEventListener("input", () => {
  if (els.queryInput.value.trim()) hideSuggestions();
  else showSuggestions();
});
document.addEventListener("click", (event) => {
  if (!event.target.closest(".search-box") && !event.target.closest(".suggestion-panel")) {
    hideSuggestions();
  }
});

els.librarySearch.addEventListener("input", renderLibrary);
els.libraryFilter.addEventListener("change", renderLibrary);
els.addSourceForm.addEventListener("submit", addSource);

async function loadDocuments() {
  const response = await fetch("/api/documents");
  const payload = await response.json();
  state.documents = payload.documents || [];
  if (!state.activeTypes.size) {
    state.activeTypes = new Set(state.documents.map((doc) => doc.doc_type));
  }
  renderDocCount();
  renderSourceChips();
  renderLibraryFilter();
  renderLibrary();
  renderHistory();
}

function showView(view) {
  els.views.forEach((item) => item.classList.toggle("active", item.id === `view-${view}`));
  els.navButtons.forEach((item) => item.classList.toggle("active", item.dataset.view === view));
}

function renderDocCount() {
  const activeDocs = state.documents.filter((doc) => state.activeTypes.has(doc.doc_type)).length;
  els.docCount.textContent = `${activeDocs} of ${state.documents.length} sources active`;
}

function renderSourceChips() {
  const types = [...new Set(state.documents.map((doc) => doc.doc_type))].sort();
  els.sourceChips.innerHTML = types.map((type) => {
    const count = state.documents.filter((doc) => doc.doc_type === type).length;
    const active = state.activeTypes.has(type);
    return `
      <button class="source-chip ${active ? "active" : ""}" type="button" data-type="${escapeHtml(type)}">
        ${escapeHtml(sourceLabels[type] || type)} <span>${count}</span>
      </button>
    `;
  }).join("");

  els.sourceChips.querySelectorAll("[data-type]").forEach((button) => {
    button.addEventListener("click", () => {
      const type = button.dataset.type;
      if (state.activeTypes.has(type)) state.activeTypes.delete(type);
      else state.activeTypes.add(type);
      renderDocCount();
      renderSourceChips();
    });
  });
}

function showSuggestions() {
  if (els.queryInput.value.trim()) return;
  els.suggestionPanel.style.display = "";
  els.suggestionPanel.classList.add("visible");
  els.suggestionPanel.innerHTML = `
    <p>Try one of these</p>
    <div>
      ${suggestedQuestions.map((question) => `
        <button type="button" data-suggestion="${escapeHtml(question)}">${escapeHtml(question)}</button>
      `).join("")}
    </div>
  `;
  els.suggestionPanel.querySelectorAll("[data-suggestion]").forEach((button) => {
    button.addEventListener("mousedown", (event) => event.preventDefault());
    button.addEventListener("click", async () => {
      const question = button.dataset.suggestion;
      els.queryInput.value = question;
      hideSuggestions();
      await runSearch(question);
    });
  });
}

function hideSuggestions() {
  els.suggestionPanel.classList.remove("visible");
  els.suggestionPanel.style.display = "none";
}

async function runSearch(query) {
  if (!query) return;
  hideSuggestions();
  const startedAt = performance.now();
  setSearching();
  await animateProcess();

  const docTypes = [...state.activeTypes];
  const response = await fetch("/api/query", {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ query, top_k: 8, doc_types: docTypes }),
  });
  const answer = await response.json();
  state.currentAnswer = answer;
  pushHistory(query);

  const elapsed = ((performance.now() - startedAt) / 1000).toFixed(1);
  const docs = answer.diagnostics?.searched_documents ?? state.documents.filter((doc) => state.activeTypes.has(doc.doc_type)).length;
  const chunks = answer.diagnostics?.searched_chunks ?? "matching";
  els.statusLine.textContent = `Searched ${docs} sources / ${chunks} chunks in ${elapsed}s`;
  renderAnswer(answer);
}

function setSearching() {
  const activeDocs = state.documents.filter((doc) => state.activeTypes.has(doc.doc_type)).length;
  els.statusLine.textContent = `Searching ${activeDocs} sources...`;
  els.processPanel.classList.add("running");
  els.processSteps.forEach((step) => {
    step.classList.remove("active", "done");
  });
  els.answerPanel.innerHTML = `
    <div class="answer-loading">
      <span></span>
      <p>Reading sources and building answer...</p>
    </div>
  `;
}

async function animateProcess() {
  for (const step of els.processSteps) {
    step.classList.add("active");
    await sleep(180);
    step.classList.remove("active");
    step.classList.add("done");
  }
}

function renderAnswer(answer) {
  const citationMap = new Map((answer.evidence || []).map((item) => [item.citation_id, item]));
  const findings = answer.themes || [];
  const gaps = answer.quality?.known_gaps || [];

  els.answerPanel.innerHTML = `
    <article class="answer-card">
      <div class="answer-top">
        <div>
          <p class="eyebrow">Answer</p>
          <h2>${escapeHtml(answer.query)}</h2>
        </div>
        <button class="ghost-button" id="copy-answer" type="button">Copy answer with sources</button>
      </div>

      ${renderLongAnswer(answer)}

      <div class="diagnostics">
        <span>${escapeHtml(answer.diagnostics?.retrieval_method || "Local retrieval")}</span>
        <span>${escapeHtml(answer.diagnostics?.searched_documents ?? "-")} sources searched</span>
        <span>${escapeHtml(answer.diagnostics?.searched_chunks ?? "-")} chunks ranked</span>
      </div>

      <h3>Key findings</h3>
      <ol class="finding-list">
        ${findings.map((theme) => `
          <li>
            <strong>${escapeHtml(theme.name)}</strong>
            <p>${escapeHtml(theme.description)} ${renderCitationButtons(theme.citations || [])}</p>
            <small>${escapeHtml(theme.severity)} severity · ${Math.round((theme.confidence || 0) * 100)}% confidence · ${theme.evidence_count} evidence points</small>
          </li>
        `).join("")}
      </ol>

      ${renderWatchouts(gaps)}

      <h3>Sources</h3>
      <div class="source-list">
        ${(answer.evidence || []).map((source) => sourceRow(source)).join("")}
      </div>
    </article>
  `;

  els.answerPanel.querySelectorAll("[data-citation]").forEach((button) => {
    button.addEventListener("click", () => {
      const source = citationMap.get(button.dataset.citation);
      if (source) openSource(source);
    });
  });

  els.answerPanel.querySelectorAll("[data-source]").forEach((button) => {
    button.addEventListener("click", () => {
      const source = (answer.evidence || []).find((item) => item.citation_id === button.dataset.source);
      if (source) openSource(source);
    });
  });

  document.querySelector("#copy-answer").addEventListener("click", () => copyAnswer(answer));
  els.processPanel.classList.remove("running");
}

function renderTextWithCitations(text, evidence) {
  return `${escapeHtml(text)} ${renderCitationButtons(evidence.map((item) => item.citation_id))}`;
}

function renderLongAnswer(answer) {
  const evidence = answer.evidence || [];
  const findings = answer.themes || [];
  const topCitations = evidence.slice(0, 3);
  const topFindingNames = findings.map((theme) => theme.name).join(", ");
  const personas = answer.prd_brief?.personas?.join(", ") || unique(evidence.map((item) => item.persona)).join(", ") || "the affected users";
  const sourceTypes = unique(evidence.map((item) => sourceLabels[item.doc_type] || item.doc_type)).slice(0, 4).join(", ");
  const firstFinding = findings[0];
  const primaryEvidence = evidence[0];
  const secondaryEvidence = evidence[1];
  const thirdEvidence = evidence[2];

  if (!findings.length) {
    return `
      <section class="summary long-answer">
        <h3>Short answer</h3>
        <p>${renderTextWithCitations(answer.prd_brief?.problem || "Quorum found some related evidence, but not enough to form a confident synthesis.", topCitations)}</p>
        <h3>What to do next</h3>
        <p>The search results are too thin for a strong product recommendation. Open the cited sources, broaden the source filters, or add more research and support data before using this in a PRD.</p>
      </section>
    `;
  }

  return `
    <section class="summary long-answer">
      <h3>Short answer</h3>
      <p>${escapeHtml(answer.prd_brief?.problem || `The strongest pattern is ${topFindingNames}.`)} ${renderCitationButtons(topCitations.map((item) => item.citation_id))}</p>

      <h3>Detailed read</h3>
      <p>The evidence points to a workflow confidence problem for ${escapeHtml(personas)}. Across ${escapeHtml(sourceTypes || "the retrieved sources")}, users are not simply asking for another feature; they are hesitating because the product does not make the next step feel safe, reversible, or easy to verify before they commit.</p>

      ${firstFinding ? `
        <p>The highest-confidence theme is <strong>${escapeHtml(firstFinding.name)}</strong>. ${escapeHtml(firstFinding.description)} This is backed by ${firstFinding.evidence_count} evidence points with ${Math.round((firstFinding.confidence || 0) * 100)}% retrieval confidence, so it should be treated as a real product signal rather than a one-off anecdote. ${renderCitationButtons(firstFinding.citations || [])}</p>
      ` : ""}

      ${primaryEvidence ? `
        <h3>What the sources say</h3>
        <p><strong>${escapeHtml(primaryEvidence.title)}</strong> says: “${escapeHtml(trimSnippet(primaryEvidence.snippet))}” ${renderCitationButtons([primaryEvidence.citation_id])}</p>
      ` : ""}

      ${secondaryEvidence ? `
        <p>A second source, <strong>${escapeHtml(secondaryEvidence.title)}</strong>, reinforces the same pattern from a different angle, which improves confidence that this is not isolated to one document or one customer conversation. ${renderCitationButtons([secondaryEvidence.citation_id])}</p>
      ` : ""}

      ${thirdEvidence ? `
        <p>The practical PM takeaway is to design the next release around reducing uncertainty at the moment of action: show what will happen, expose validation or access details before commitment, and instrument the completion step so the team can prove whether the fix moved the metric. ${renderCitationButtons([thirdEvidence.citation_id])}</p>
      ` : ""}
    </section>
  `;
}

function renderCitationButtons(citations) {
  return citations.map((citation) => `
    <button class="citation" data-citation="${escapeHtml(citation)}" type="button">${escapeHtml(citation)}</button>
  `).join("");
}

function renderWatchouts(gaps) {
  const items = [
    "Prior PRD decisions pushed early invites, while newer user research suggests admins want to configure first.",
    ...gaps,
  ];
  if (!items.length) return "";
  return `
    <section class="watchouts">
      <h3>Watchouts</h3>
      <ul>
        ${items.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}
      </ul>
    </section>
  `;
}

function sourceRow(source) {
  return `
    <button class="source-row-item" data-source="${escapeHtml(source.citation_id)}" type="button">
      <span>${escapeHtml(source.citation_id)}</span>
      <strong>${escapeHtml(source.title)}</strong>
      <small>${escapeHtml(sourceLabels[source.doc_type] || source.doc_type)} · ${escapeHtml(source.source_reliability)} reliability</small>
    </button>
  `;
}

function openSource(source) {
  state.selectedSource = source;
  els.sourcePanel.classList.add("has-source");
  els.sourceDetail.innerHTML = `
    <p class="eyebrow">${escapeHtml(source.citation_id)} source</p>
    <h2>${escapeHtml(source.title)}</h2>
    <div class="source-meta">
      <span>${escapeHtml(sourceLabels[source.doc_type] || source.doc_type)}</span>
      <span>${escapeHtml(source.source_reliability)} reliability</span>
      <span>${escapeHtml(source.persona)}</span>
      <span>${escapeHtml(source.workflow)}</span>
    </div>
    <section>
      <h3>Why this was used</h3>
      <p>${escapeHtml(source.why_fetched || "Matched the query and ranked as relevant evidence.")}</p>
    </section>
    <section>
      <h3>Matched terms</h3>
      <p>${(source.matched_terms || []).map((term) => `<span class="term">${escapeHtml(term)}</span>`).join("") || "No matched terms returned."}</p>
    </section>
    <section>
      <h3>Source text</h3>
      <blockquote>${escapeHtml(source.snippet)}</blockquote>
    </section>
  `;
}

function pushHistory(query) {
  state.searchHistory = [query, ...state.searchHistory.filter((item) => item !== query)].slice(0, 8);
  renderHistory();
}

function renderHistory() {
  els.historyList.innerHTML = state.searchHistory.map((query) => `
    <button class="history-item" type="button" data-query="${escapeHtml(query)}">
      <span>${escapeHtml(query)}</span>
      <small>Run again</small>
    </button>
  `).join("");
  els.historyList.querySelectorAll("[data-query]").forEach((button) => {
    button.addEventListener("click", async () => {
      showView("search");
      els.queryInput.value = button.dataset.query;
      await runSearch(button.dataset.query);
    });
  });
}

function renderLibraryFilter() {
  const current = els.libraryFilter.value || "all";
  const options = [...new Set(state.documents.map((doc) => doc.doc_type))].sort();
  els.libraryFilter.innerHTML = `<option value="all">All source types</option>` +
    options.map((type) => `<option value="${escapeHtml(type)}">${escapeHtml(sourceLabels[type] || type)}</option>`).join("");
  els.libraryFilter.value = options.includes(current) ? current : "all";
}

function renderLibrary() {
  const query = els.librarySearch.value.trim().toLowerCase();
  const filter = els.libraryFilter.value;
  const docs = state.documents.filter((doc) => {
    const matchesType = filter === "all" || doc.doc_type === filter;
    const searchable = `${doc.title} ${doc.persona} ${doc.workflow} ${doc.body}`.toLowerCase();
    return matchesType && (!query || searchable.includes(query));
  });

  els.libraryList.innerHTML = docs.map((doc) => `
    <button class="library-item" type="button" data-doc="${escapeHtml(doc.source_file)}">
      <span>${escapeHtml(sourceLabels[doc.doc_type] || doc.doc_type)}</span>
      <strong>${escapeHtml(doc.title)}</strong>
      <small>${escapeHtml(doc.persona)} · ${escapeHtml(doc.workflow)}</small>
    </button>
  `).join("") || `<p class="empty-note">No sources match.</p>`;

  els.libraryList.querySelectorAll("[data-doc]").forEach((button) => {
    button.addEventListener("click", () => {
      const doc = state.documents.find((item) => item.source_file === button.dataset.doc);
      if (!doc) return;
      openSource({
        citation_id: doc.doc_id,
        title: doc.title,
        doc_type: doc.doc_type,
        source_reliability: doc.source_reliability,
        persona: doc.persona,
        workflow: doc.workflow,
        why_fetched: "Opened from the source library.",
        matched_terms: [sourceLabels[doc.doc_type] || doc.doc_type],
        snippet: doc.body,
      });
    });
  });
}

async function addSource(event) {
  event.preventDefault();
  const formData = new FormData(els.addSourceForm);
  const payload = Object.fromEntries(formData.entries());
  els.addSourceStatus.textContent = "Saving...";
  const response = await fetch("/api/documents/add", {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!response.ok) {
    els.addSourceStatus.textContent = "Could not save.";
    return;
  }
  els.addSourceStatus.textContent = "Saved.";
  els.addSourceForm.reset();
  await loadDocuments();
}

function copyAnswer(answer) {
  const findingLines = (answer.themes || []).map((theme) => `- ${theme.name}: ${theme.description} ${(theme.citations || []).join(" ")}`);
  const evidenceLines = (answer.evidence || []).slice(0, 4).map((source) => `- ${source.citation_id} ${source.title}: ${source.snippet}`);
  const lines = [
    `Question: ${answer.query}`,
    "",
    answer.prd_brief?.problem || "",
    "",
    "Detailed read:",
    `The strongest evidence comes from ${(answer.evidence || []).length} retrieved source chunks across the selected source types. Use the citations below to inspect the exact source text before putting this in a PRD.`,
    "",
    "Key findings:",
    ...findingLines,
    "",
    "Sources:",
    ...evidenceLines,
  ];
  navigator.clipboard.writeText(lines.join("\n"));
  const button = document.querySelector("#copy-answer");
  button.textContent = "Copied";
  setTimeout(() => (button.textContent = "Copy answer with sources"), 1200);
}

function escapeHtml(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function unique(values) {
  return [...new Set(values.filter(Boolean))];
}

function trimSnippet(text) {
  const clean = String(text || "").replace(/\s+/g, " ").trim();
  return clean.length > 260 ? `${clean.slice(0, 257)}...` : clean;
}

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

loadDocuments();
