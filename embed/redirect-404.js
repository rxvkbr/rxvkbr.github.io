/* For the Webflow 404 page: sends an old Webflow address to the same
   path on rxvkbr.github.io, where the page now lives. */
(function () {
  var p = location.pathname;
  if (p === "/404") return;
  location.replace("https://rxvkbr.github.io" + p + location.hash);
})();
