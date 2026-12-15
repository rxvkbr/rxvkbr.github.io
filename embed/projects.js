/* Andrew Amand — project cards for any page (Webflow included).
   Usage:  <div data-aa-projects></div>
           <script src="https://rxvkbr.github.io/embed/projects.js" defer></script>
   The list itself lives in https://rxvkbr.github.io/projects.json,
   so a change in git shows up on every page that embeds this. */
(function () {
  var SRC = "https://rxvkbr.github.io/projects.json";
  var css =
    ".aa-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin:24px 0;font-family:inherit}" +
    ".aa-card{display:flex;flex-direction:column;gap:8px;padding:20px;border:1px solid rgba(18,185,129,.45);border-radius:14px;background:rgba(0,0,0,.25);color:inherit;text-decoration:none;transition:border-color .2s,transform .2s}" +
    ".aa-card:hover,.aa-card:focus-visible{border-color:#1fe9a5;transform:translateY(-2px)}" +
    ".aa-kind{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#12b981}" +
    ".aa-title{font-size:20px;line-height:1.2;margin:0}" +
    ".aa-text{font-size:15px;line-height:1.5;opacity:.85;margin:0}" +
    ".aa-code{font-size:13px;color:#12b981;margin-top:auto}";

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }

  function render(box, data) {
    var grid = el("div", "aa-grid");
    (data.projects || []).forEach(function (p) {
      var a = el("a", "aa-card");
      a.href = p.url;
      a.target = "_blank";
      a.rel = "noopener";
      a.appendChild(el("span", "aa-kind", p.kind));
      a.appendChild(el("h3", "aa-title", p.title));
      a.appendChild(el("p", "aa-text", p.text));
      if (p.code) a.appendChild(el("span", "aa-code", "код на GitHub →"));
      grid.appendChild(a);
    });
    box.innerHTML = "";
    box.appendChild(grid);
  }

  function start() {
    var boxes = document.querySelectorAll("[data-aa-projects]");
    if (!boxes.length) return;
    var style = el("style");
    style.textContent = css;
    document.head.appendChild(style);
    fetch(SRC, { cache: "no-cache" })
      .then(function (r) { return r.json(); })
      .then(function (data) { boxes.forEach(function (b) { render(b, data); }); })
      .catch(function () {
        boxes.forEach(function (b) {
          b.innerHTML = '<p><a href="https://rxvkbr.github.io/">rxvkbr.github.io</a></p>';
        });
      });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
