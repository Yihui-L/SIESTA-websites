// Preserve bookmarks to sections of the original single-page manual.
(() => {
  const routes = {
  "physics": "physics.html#physics",
  "physics-title": "physics.html#physics-title",
  "ipo": "io.html#ipo",
  "run": "run.html#run",
  "changes": "changes.html#changes",
  "evolution": "changes.html#evolution",
  "mesh": "mesh-changes.html#mesh",
  "io-changes": "io-changes.html#io-changes",
  "parallel": "parallel.html#parallel",
  "tests": "tests.html#tests",
  "verification": "verification.html#verification"
};
  function openSection() {
    const key = location.hash.slice(1);
    if (Object.prototype.hasOwnProperty.call(routes, key)) location.replace(routes[key]);
  }
  window.addEventListener("hashchange", openSection);
  openSection();
})();
