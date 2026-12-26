// Month calendar on the home page. Dates are plain "YYYY-MM-DD" strings in
// Pakistan time, worked on in UTC here so the visitor's own time zone never
// moves an event to another day.
(() => {
  const root = document.getElementById("calendar");
  const { today: serverToday, entries } = JSON.parse(document.getElementById("calendar-data").textContent);
  const heading = root.querySelector("#calendar-month");
  const body = root.querySelector("tbody");
  const details = root.querySelector(".calendar__details");

  const pakistanToday = () => {
    try {
      return new Intl.DateTimeFormat("en-CA", {
        timeZone: "Asia/Karachi", year: "numeric", month: "2-digit", day: "2-digit",
      }).format(new Date());
    } catch {
      return serverToday;
    }
  };
  const format = (date, options) => new Intl.DateTimeFormat("en-GB", { timeZone: "UTC", ...options }).format(date);
  const iso = (date) => date.toISOString().slice(0, 10);
  const node = (tag, text) => {
    const element = document.createElement(tag);
    if (text) element.textContent = text;
    return element;
  };

  const byDate = new Map();
  entries.forEach((entry) => byDate.set(entry.date, [...(byDate.get(entry.date) || []), entry]));

  const today = pakistanToday();
  const next = entries.find((entry) => entry.date >= today);
  let [year, month] = (next ? next.date : today).split("-").map(Number);
  let selected = next ? next.date : null;

  function showDetails() {
    details.replaceChildren();
    const chosen = byDate.get(selected);
    if (!chosen) {
      const monthKey = `${year}-${String(month).padStart(2, "0")}`;
      const any = entries.some((entry) => entry.date.startsWith(monthKey));
      details.append(node("p", any ? "Choose a marked day to see what is on." : "Nothing is planned for this month."));
      return;
    }
    chosen.forEach((entry) => {
      const slip = node("article");
      const day = format(new Date(`${entry.date}T00:00:00Z`), { weekday: "long", day: "numeric", month: "long" });
      slip.append(node("h4", entry.title));
      slip.append(node("p", [entry.kind, day, entry.time, entry.venue].filter(Boolean).join(", ")));
      if (entry.text) slip.append(node("p", entry.text));
      if (entry.url) {
        const link = node("a", "Event details");
        link.href = entry.url;
        slip.append(link);
      }
      details.append(slip);
    });
  }

  function dayCell(date) {
    const key = iso(date);
    const cell = node("td");
    if (key === today) cell.className = "is-today";
    const events = byDate.get(key);
    const inner = node(events ? "button" : "span", String(date.getUTCDate()));
    if (events) {
      inner.type = "button";
      inner.setAttribute("aria-pressed", String(key === selected));
      inner.setAttribute("aria-label", `${format(date, { day: "numeric", month: "long" })}: ${events.map((e) => e.title).join("; ")}`);
      inner.addEventListener("click", () => {
        selected = key;
        body.querySelectorAll("button").forEach((button) => button.setAttribute("aria-pressed", String(button === inner)));
        showDetails();
      });
    }
    if (key === today) inner.setAttribute("aria-current", "date");
    cell.append(inner);
    return cell;
  }

  function draw() {
    const first = new Date(Date.UTC(year, month - 1, 1));
    const days = new Date(Date.UTC(year, month, 0)).getUTCDate();
    const lead = (first.getUTCDay() + 6) % 7; // weeks start on Monday
    heading.textContent = format(first, { month: "long", year: "numeric" });
    body.replaceChildren();
    // Always six rows, so the buttons stay put from month to month.
    for (let row = 0; row < 6; row += 1) {
      const line = node("tr");
      for (let column = 0; column < 7; column += 1) {
        const day = row * 7 + column - lead + 1;
        line.append(day >= 1 && day <= days ? dayCell(new Date(Date.UTC(year, month - 1, day))) : node("td"));
      }
      body.append(line);
    }
    showDetails();
  }

  root.querySelectorAll("[data-step]").forEach((button) => {
    button.addEventListener("click", () => {
      const moved = new Date(Date.UTC(year, month - 1 + Number(button.dataset.step), 1));
      year = moved.getUTCFullYear();
      month = moved.getUTCMonth() + 1;
      selected = null;
      draw();
    });
  });

  draw();
  root.hidden = false;
})();
