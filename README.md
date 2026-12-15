# rxvkbr.github.io

Andrew Amand: головна сторінка з усіма проєктами і архів першої версії сайту, перенесений з Webflow.

## Що тут лежить

- `index.html` — головна-хаб: картки проєктів з `projects.json`, посилання на архів і соцмережі.
- `arkhiv/` — список усіх старих сторінок.
- `*.html`, `psyholingvistyka/`, `psycholinguistics/` — сторінки з Webflow, без змін у тексті, за тими самими адресами (`/autobiography`, `/psyholingvistyka/...`).
- `home-2025.html` — стара головна з Webflow.
- `cdn.prod.website-files.com/` — картинки, стилі, PDF зі старого сайту.
- `projects.json` — список проєктів. Його читають і хаб, і вставка на Webflow.
- `embed/projects.js` — картки проєктів для будь-якої сторінки (зокрема Webflow):

  ```html
  <div data-aa-projects></div>
  <script src="https://rxvkbr.github.io/embed/projects.js" defer></script>
  ```

- `embed/redirect-404.js` — для сторінки 404 на Webflow: старі адреси ведуть на ту саму адресу тут.

## Як додати проєкт

1. Додай запис у `projects.json`.
2. `python3 tools/build_pages.py`
3. Commit і push. Вставка на Webflow підхопить зміни сама.

## Інструменти

- `tools/flatten_mirror.py` — переносить свіжу копію Webflow у корінь сайту.
- `tools/build_pages.py` — збирає `index.html` і `arkhiv/index.html`.
- `.github/workflows/mirror-webflow.yml` — ручне оновлення копії з Webflow, поки старі сторінки там ще опубліковані.

Сайт публікується через GitHub Pages з гілки main, папка / (root).
