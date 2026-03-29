let currentMode = "url";

function setMode(mode) {
  currentMode = mode;

  // Toggle button styles
  document.getElementById("btn-url").classList.toggle("active", mode === "url");
  document.getElementById("btn-code").classList.toggle("active", mode === "code");

  // Show/hide inputs
  document.getElementById("url-input-group").classList.toggle("hidden", mode !== "url");
  document.getElementById("code-input-group").classList.toggle("hidden", mode !== "code");

  // Clear previous results
  clearResults();
}

async function runScan() {
  const payload = currentMode === "url"
    ? document.getElementById("url-input").value.trim()
    : document.getElementById("code-input").value.trim();

  if (!payload) {
    alert("Please enter a URL or code snippet first.");
    return;
  }

  // Show loader, hide results
  setLoading(true);
  clearResults();

  try {
    const response = await fetch("/scan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ type: currentMode, payload })
    });

    const data = await response.json();

    if (data.error) {
      showError(data.error);
      return;
    }

    renderRawFindings(data);
    renderReport(data.report);

  } catch (err) {
    showError("Could not connect to the server. Is Flask running?");
  } finally {
    setLoading(false);
  }
}

function renderRawFindings(data) {
  const container = document.getElementById("findings-list");

  if (data.scan_type === "url") {
    const { missing, present, error } = data.raw;

    if (error) {
      container.innerHTML = `<p class="badge danger">Error fetching URL: ${error}</p>`;
      return;
    }

    let html = "";

    if (missing.length === 0) {
      html += `<p class="badge success">All security headers present ✓</p>`;
    } else {
      html += `<p class="badge danger">${missing.length} missing header(s)</p>`;
      missing.forEach(h => {
        html += `
          <div class="finding missing">
            <span class="label">MISSING</span>
            <strong>${h.header}</strong>
            <p>${h.why_it_matters}</p>
          </div>`;
      });
    }

    present.forEach(h => {
      html += `
        <div class="finding present">
          <span class="label">PRESENT</span>
          <strong>${h.header}</strong>
          <code>${h.value}</code>
        </div>`;
    });

    container.innerHTML = html;

  } else {
    // Code scan
    const { findings, safe } = data.raw;

    if (safe) {
      container.innerHTML = `<p class="badge success">No SQL injection patterns detected ✓</p>`;
    } else {
      let html = `<p class="badge danger">${findings.length} pattern(s) detected</p>`;
      findings.forEach(f => {
        html += `
          <div class="finding missing">
            <span class="label">DETECTED</span>
            <strong>${f.pattern}</strong>
            <code>${f.matches.join(", ")}</code>
          </div>`;
      });
      container.innerHTML = html;
    }
  }

  document.getElementById("results-panel").classList.remove("hidden");
}

function renderReport(reportText) {
  // Convert newlines to paragraphs for readability
  const formatted = reportText
    .split("\n\n")
    .filter(p => p.trim())
    .map(p => `<p>${p.replace(/\n/g, "<br>")}</p>`)
    .join("");

  document.getElementById("report-content").innerHTML = formatted;
}

function setLoading(state) {
  document.getElementById("loader").classList.toggle("hidden", !state);
  document.getElementById("scan-btn").disabled = state;
  document.getElementById("scan-btn").textContent = state
    ? "Scanning..." : "Run Security Scan";
}

function showError(msg) {
  document.getElementById("findings-list").innerHTML =
    `<p class="badge danger">${msg}</p>`;
  document.getElementById("results-panel").classList.remove("hidden");
}

function clearResults() {
  document.getElementById("findings-list").innerHTML = "";
  document.getElementById("report-content").innerHTML = "";
  document.getElementById("results-panel").classList.add("hidden");
}