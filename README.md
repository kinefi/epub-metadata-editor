[![GitHub Pages](https://img.shields.io/badge/Live_Demo-GitHub_Pages-2ea44f?style=for-the-badge&logo=github)](https://tekrei.github.io/epub-metadata-editor)
[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg?style=for-the-badge)](LICENSE)

# EPUB Metadata Editor

A lightweight, browser-based EPUB metadata and cover editor. It runs entirely
in the browser, requires no installation or server, and does not upload your
book files to a remote service.

**Live application:** [https://tekrei.github.io/epub-metadata-editor](https://tekrei.github.io/epub-metadata-editor)

## Browser Application

Open `index.html` directly in a modern browser, or use the live GitHub Pages
version.

### Features

- Edit common EPUB metadata, including title, author, publisher, language,
  identifier, publication date, subject, series, and description.
- Detect and preview an existing EPUB cover.
- Replace the cover with a JPG, PNG, or WebP image.
- Convert EPUB 2 books to EPUB 3 and add a basic navigation document.
- Download the updated EPUB with a filename based on its year, title, and author.
- Process all book contents locally in the browser.

### Technologies

- HTML5 and vanilla JavaScript
- [Tailwind CSS](https://tailwindcss.com/)
- [JSZip](https://stuk.github.io/jszip/)
- DOMParser and XMLSerializer

The browser application leaves the EPUB text, chapter structure, and HTML
content unchanged unless a cover or metadata field is updated. EPUB 2-to-EPUB
3 conversion adds `nav.xhtml` when it is missing.

### Running Locally

Download or clone the repository, then open `index.html` in your browser. A
local web server is not required.

## Python Desktop Application

A Python desktop interface for viewing and editing EPUB metadata, built with
PySide6.

### Desktop Features

- View and edit EPUB 2 and EPUB 3 metadata.
- Fetch metadata by ISBN from Google Books and Open Library.
- Compare metadata side by side and selectively merge changes.
- View, update, clear, or download cover images.
- Batch-renaming based on customizable metadata templates.
- Search and filter hierarchical folders and select ranges with Shift+Click.
- Move files to the trash or open their containing folder.
- Use background threads for network and file operations.
- Manipulate EPUB archives with `zipfile` and `lxml`.
- Scan directories recursively for EPUB files.
- Provide a native Qt interface using PySide6.

### Libraries

- **Package manager:** uv
- **UI framework:** PySide6 (Qt)
- **XML processing:** `lxml`
- **Archive handling:** Built-in `zipfile`

### Installation

This project is primarily tested on GNU/Linux and uses PySide6 for the desktop
interface.

#### Linux system dependencies (Ubuntu/Debian, X11)

PySide6 includes Qt, but the X11 platform plugin also needs system libraries:

```bash
sudo apt install libgl1 libegl1 libxkbcommon0 libxkbcommon-x11-0 \
    libxcb-cursor0 libxcb-icccm4 libxcb-keysyms1 libxcb-shape0 libxcb-xkb1
```

Running the desktop UI requires an active X11 or Wayland display. Headless
containers need display forwarding or a virtual desktop; installing these
libraries alone does not provide a display server.

#### Development container

Open the repository in a Dev Container to use the project's Python, `uv`,
Qt runtime libraries, and VS Code Python/Ruff extensions. The container runs
`uv sync --all-extras --dev` after creation. Running the desktop UI still
requires display forwarding or a virtual desktop.

#### Install dependencies

Using `uv` to manage the virtual environment and dependencies:

```bash
uv sync
uv run pre-commit install
```

### Running the desktop application

- **Standard:** `uv run epub-editor`
- **Development:** `uv run python -m epub_metadata_editor.main`

### Development

This project uses `ruff` for linting and formatting via `pre-commit`.

- **Install hooks:** `uv run pre-commit install`
- **Run manually:** `uv run pre-commit run --all-files`

### Standalone build

Install the optional build dependencies and create a platform executable:

```bash
uv sync --extra build
uv run pyinstaller epub_metadata_editor.spec
```

## License

This project is licensed under the Apache License 2.0. See
[LICENSE](LICENSE) for details.
