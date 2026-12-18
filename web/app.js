// Chart catalog — paths now served by FastAPI at /charts/<page>/<file>
const chartCatalog = {
  overview: [
    { title: "Sales growth by year",   path: "/charts/page4_market_trends/by_year.png" },
    { title: "Buyers by city tier",    path: "/charts/page1_audience/city_tier.png" },
    { title: "EV adoption by state",   path: "/charts/page4_market_trends/by_state.png" },
    { title: "Vehicle category mix",   path: "/charts/page3_vehicle/vehicle_category.png" },
  ],
  audience: [
    { title: "EV adoption by city tier", path: "/charts/page1_audience/city_tier.png" },
    { title: "EV buyers by age group",   path: "/charts/page1_audience/age_group.png" },
    { title: "Buyers by annual income",  path: "/charts/page1_audience/annual_income.png" },
    { title: "Primary usage",            path: "/charts/page1_audience/primary_usage.png" },
  ],
  motivation: [
    { title: "Home charging availability", path: "/charts/page2_motivation/home_charging.png" },
    { title: "Primary adoption driver",    path: "/charts/page2_motivation/adoption_driver.png" },
    { title: "Petrol price distribution",  path: "/charts/page2_motivation/petrol_price.png" },
    { title: "Fast charging time",         path: "/charts/page2_motivation/fast_charging_time.png" },
    { title: "Battery capacity",           path: "/charts/page2_motivation/battery_capacity.png" },
  ],
  vehicle: [
    { title: "Adoption by manufacturer", path: "/charts/page3_vehicle/manufacturer.png" },
    { title: "Popular models",           path: "/charts/page3_vehicle/model_name.png" },
    { title: "Vehicle category mix",     path: "/charts/page3_vehicle/vehicle_category.png" },
  ],
  market: [
    { title: "Sales growth by year",         path: "/charts/page4_market_trends/by_year.png" },
    { title: "EV adoption by state",         path: "/charts/page4_market_trends/by_state.png" },
    { title: "Sales by year and city tier",  path: "/charts/page4_market_trends/by_city_tier.png" },
    { title: "Price distribution",           path: "/charts/page4_market_trends/price_distribution.png" },
    { title: "Yearly price trend",           path: "/charts/page4_market_trends/yearly_price_trend.png" },
    { title: "Price across states",          path: "/charts/page4_market_trends/price_by_state.png" },
    { title: "Buyer satisfaction by year",   path: "/charts/page4_market_trends/satisfaction_by_year.png" },
  ],
};

const titles = {
  overview:   ["EV adoption overview",     "Key insights"],
  audience:   ["Audience profile",          "Who is buying EVs"],
  motivation: ["Adoption motivation",       "What drives purchase decisions"],
  vehicle:    ["Vehicle analysis",          "Model and category performance"],
  market:     ["Market trends",             "Growth and pricing dynamics"],
};

let records = [];
let activeSection = "overview";

// ---------------------------------------------------------------------------
// Bootstrap — load data from FastAPI
// ---------------------------------------------------------------------------
async function loadData() {
  const response = await fetch("/api/data");
  if (!response.ok) {
    console.error("Failed to load data:", response.statusText);
    return;
  }
  const data = await response.json();
  records = data.records;

  const stateFilter = document.getElementById("stateFilter");
  data.states.forEach((state) => {
    const option = document.createElement("option");
    option.value = state;
    option.textContent = state;
    stateFilter.append(option);
  });

  render();
}

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------
function formatLakhs(value) {
  return `₹${value.toFixed(1)}L`;
}

function formatRupees(value) {
  return `₹${Number(value).toLocaleString("en-IN", { maximumFractionDigits: 0 })}`;
}

function average(records, field) {
  return records.reduce((sum, row) => sum + row[field], 0) / (records.length || 1);
}

function getFilteredRecords() {
  const state = document.getElementById("stateFilter").value;
  return state === "All" ? records : records.filter((row) => row.state === state);
}

// ---------------------------------------------------------------------------
// Metrics — fetched from /api/metrics for accuracy
// ---------------------------------------------------------------------------
async function renderMetrics() {
  const state = document.getElementById("stateFilter").value;
  const url = `/api/metrics?state=${encodeURIComponent(state)}`;

  let m;
  try {
    const res = await fetch(url);
    if (!res.ok) throw new Error(`Metrics request failed: ${res.status}`);
    m = await res.json();
  } catch (error) {
    console.error("Failed to load metrics; calculating from loaded records:", error);
    // Fallback: compute client-side from cached records
    const filtered = getFilteredRecords();
    m = {
      records:          filtered.length,
      avg_price:        average(filtered, "price"),
      avg_satisfaction: average(filtered, "satisfaction"),
      total_co2:        filtered.reduce((s, r) => s + r.co2, 0),
      top_state:        "N/A",
      avg_driving_range_km: average(filtered, "driving_range_km"),
      avg_battery_capacity_kwh: average(filtered, "battery_capacity"),
      avg_fast_charge_time_hours: average(filtered, "fast_charge_time"),
      avg_govt_subsidy_inr: average(filtered, "govt_subsidy"),
    };
  }

  document.getElementById("metrics").innerHTML = `
    <article class="metric-card">
      <span class="metric-label">EV records</span>
      <strong class="metric-value">${m.records.toLocaleString("en-IN")}</strong>
      <span class="metric-detail">Clean dataset</span>
    </article>
    <article class="metric-card">
      <span class="metric-label">Avg. ex-showroom price</span>
      <strong class="metric-value">${formatLakhs(m.avg_price)}</strong>
      <span class="metric-detail">Across all categories</span>
    </article>
    <article class="metric-card">
      <span class="metric-label">Avg. buyer satisfaction</span>
      <strong class="metric-value">${Number(m.avg_satisfaction).toFixed(2)} / 5</strong>
      <span class="metric-detail">Customer sentiment</span>
    </article>
    <article class="metric-card">
      <span class="metric-label">CO₂ emissions saved</span>
      <strong class="metric-value">${Number(m.total_co2).toFixed(1)} t</strong>
      <span class="metric-detail">${state === "All" ? `Top state: ${m.top_state}` : state}</span>
    </article>
    <article class="metric-card">
      <span class="metric-label">Avg. driving range</span>
      <strong class="metric-value">${Number(m.avg_driving_range_km).toFixed(1)} km</strong>
      <span class="metric-detail">Per vehicle</span>
    </article>
    <article class="metric-card">
      <span class="metric-label">Avg. battery capacity</span>
      <strong class="metric-value">${Number(m.avg_battery_capacity_kwh).toFixed(1)} kWh</strong>
      <span class="metric-detail">Across vehicle categories</span>
    </article>
    <article class="metric-card">
      <span class="metric-label">Avg. fast-charge time</span>
      <strong class="metric-value">${Number(m.avg_fast_charge_time_hours).toFixed(1)} hrs</strong>
      <span class="metric-detail">Per vehicle</span>
    </article>
    <article class="metric-card">
      <span class="metric-label">Avg. government subsidy</span>
      <strong class="metric-value">${formatRupees(m.avg_govt_subsidy_inr)}</strong>
      <span class="metric-detail">Per vehicle</span>
    </article>
  `;
}

// ---------------------------------------------------------------------------
// Charts
// ---------------------------------------------------------------------------
function renderCharts() {
  const grid = document.getElementById("chartGrid");
  const query = document.getElementById("searchInput").value.trim().toLowerCase();
  let charts = chartCatalog[activeSection];
  if (query) {
    charts = charts.filter((chart) => chart.title.toLowerCase().includes(query));
  }

  if (!charts.length) {
    grid.innerHTML = `<div class="empty-state">No insights match "${query}"</div>`;
    return;
  }

  grid.innerHTML = charts
    .map(
      (chart, index) => `
    <article class="chart-card ${index === 0 ? "featured" : ""}">
      <div class="chart-card-header">
        <h3>${chart.title}</h3>
        <button class="expand-button" data-image="${chart.path}" aria-label="Expand ${chart.title}">↗</button>
      </div>
      <img src="${chart.path}" alt="${chart.title}" loading="lazy">
    </article>
  `
    )
    .join("");

  grid.querySelectorAll(".expand-button").forEach((button) => {
    button.addEventListener("click", () => openModal(button.dataset.image));
  });
}

// ---------------------------------------------------------------------------
// Render
// ---------------------------------------------------------------------------
function render() {
  document.getElementById("pageTitle").textContent = titles[activeSection][0];
  document.getElementById("sectionTitle").textContent = titles[activeSection][1];
  document.getElementById("sectionEyebrow").textContent =
    activeSection === "overview" ? "Dashboard" : activeSection;
  renderMetrics();
  renderCharts();
}

// ---------------------------------------------------------------------------
// Modal
// ---------------------------------------------------------------------------
function openModal(path) {
  const modal = document.getElementById("chartModal");
  document.getElementById("modalImage").src = path;
  modal.classList.add("open");
}

function closeModal() {
  document.getElementById("chartModal").classList.remove("open");
}

// ---------------------------------------------------------------------------
// Event listeners
// ---------------------------------------------------------------------------
document.querySelectorAll(".nav-item").forEach((button) => {
  button.addEventListener("click", () => {
    document.querySelectorAll(".nav-item").forEach((item) => item.classList.remove("active"));
    button.classList.add("active");
    activeSection = button.dataset.section;
    render();
  });
});

document.getElementById("stateFilter").addEventListener("change", render);
document.getElementById("searchInput").addEventListener("input", renderCharts);
document.getElementById("clearFilters").addEventListener("click", () => {
  document.getElementById("stateFilter").value = "All";
  document.getElementById("searchInput").value = "";
  render();
});
document.getElementById("modalClose").addEventListener("click", closeModal);
document.getElementById("chartModal").addEventListener("click", (event) => {
  if (event.target.id === "chartModal") closeModal();
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") closeModal();
});

// Download CSV via FastAPI endpoint
document.getElementById("downloadCsv").addEventListener("click", () => {
  window.location.href = "/download/csv";
});

loadData();
