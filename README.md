# mkdocs-themes

MkDocs themes inspired by classic manuals and language API references.

Install from this checkout:

```sh
python -m pip install .
```

Set `theme.name` in `mkdocs.yml` to one of the names below:

```yaml
site_name: My Manual
theme:
  name: gnu-info
```

| `theme.name` | Style |
| --- | --- |
| `gnu-info` | GNU Info / Texinfo |
| `manpage` | Unix manpage |
| `sphinx-classic` | Sphinx Classic |
| `rubydoc` | RubyDoc.info / YARD |
| `doxygen` | Doxygen HTML |
| `javadoc` | JDK API documentation |
| `rustdoc` | Rust standard library documentation |
| `pkgsite` | Go package documentation |
| `cppreference` | C++ reference |
| `haddock` | Haskell Haddock |
| `hexdocs` | Elixir HexDocs |
| `php-manual` | PHP Manual |
| `perldoc` | Perl documentation |
| `gamedev-unity` | Unity Manual |
| `gamedev-godot` | Godot documentation |
| `gamedev-unreal` | Unreal Engine documentation |
| `msdn-classic` | Classic MSDN Library |
| `apple-adc` | Apple Developer Library archive |
| `qt-assistant` | Qt Assistant desktop help |
| `gamedev-source` | Valve Developer Community wiki |
| `microsoft-learn` | Microsoft Learn |
| `apple-docc` | Apple Developer Documentation / DocC |
| `qt-docs` | Modern Qt Documentation |
| `docco` | Docco annotated source |
| `rfc-editor` | RFC Editor specifications |
| `sqlite` | SQLite language reference |
| `smalltalk-browser` | Classic Smalltalk system browser |
| `hyperspec` | Common Lisp HyperSpec |
| `ctan-catalog` | CTAN package catalog |

All themes support the built-in MkDocs search plugin.

The `manpage` theme defaults to section `1` and `General Commands Manual`.
Set `section` and `manual` under `theme` for site-wide defaults, or override
them in a page's Markdown front matter:

```yaml
---
section: 5
manual: User Commands Manual
---
```

### Theme-specific markup

- **Docco:** Enable the `md_in_html` and `fenced_code` Markdown extensions.
  Wrap each prose/code pair in `<section class="docco-row" markdown="1">`,
  with a `<div class="docco-prose" markdown="1">` followed by a
  `<div class="docco-code" markdown="1">`. See the
  [annotated example](example/docs/annotated.md). Ordinary Markdown stays in
  one column.
- **RFC Editor:** Set `abstract` in page front matter to display a plain-text
  abstract. The theme numbers the outline without changing heading text or links.
- **SQLite:** Wrap a wide diagram in `<figure class="syntax-diagram" tabindex="0">`
  so it scrolls independently and can be focused with the keyboard. See the
  [SQL syntax example](example/docs/sql-syntax.md).
- **CTAN Catalog:** Add a `package` mapping to a page's front matter to list it
  in the homepage catalog. Only pages in site navigation are listed. All fields
  are optional; quote version strings, and use a site-relative file path under
  `docs_dir` or an HTTP(S) URL for `download`.
  See the [package example](example/docs/packages/preview-style.md).

Run the demo from the checkout:

```sh
mkdocs serve -f example/mkdocs.yml
```

Change `theme.name` in `example/mkdocs.yml` to preview the same content in any theme.

## Screenshots

### GNU Info/Texinfo

![GNU Info theme with a monospace node header and an expanded site menu](screenshots/gnu-info.png)

### Unix manpage

![Manpage theme with monochrome text and a three-part running header and footer](screenshots/manpage.png)

### Sphinx Classic

![Sphinx Classic theme with a dark-blue navigation sidebar and a white document column](screenshots/sphinx-classic.png)

### RubyDoc

![RubyDoc theme with a breadcrumb and a searchable index](screenshots/rubydoc.png)

### Doxygen

![Doxygen theme with a blue navigation bar and a tree index](screenshots/doxygen.png)

### Javadoc

![Javadoc theme with a steel-blue header and a contents rail](screenshots/javadoc.png)

### Rustdoc

![Rustdoc theme with a gray documentation index and a wide search field](screenshots/rustdoc.png)

### Go pkgsite

![Go pkgsite theme with a bright blue search header and a package masthead](screenshots/pkgsite.png)

### cppreference

![cppreference theme with a compact utility bar and reference table](screenshots/cppreference.png)

### Haddock

![Haddock theme with a purple package header and shaded declarations](screenshots/haddock.png)

### HexDocs

![HexDocs theme with a dark project sidebar and a light reading pane](screenshots/hexdocs.png)

### PHP Manual

![PHP Manual theme with a purple search bar and a manual outline on the right](screenshots/php-manual.png)

### Perldoc

![Perldoc theme with a page contents block above the manual text](screenshots/perldoc.png)

### Unity Manual

![Unity Manual-inspired theme with a dark header and a manual sidebar](screenshots/gamedev-unity.png)

### Godot documentation

![Godot-inspired theme with a blue search panel and a dark navigation sidebar](screenshots/gamedev-godot.png)

### Unreal Engine documentation

![Unreal Engine-inspired theme with a dark reading pane and separate navigation and outline rails](screenshots/gamedev-unreal.png)

### Classic MSDN Library

![MSDN-inspired theme with a compact toolbar and a documented topics tree](screenshots/msdn-classic.png)

### Apple Developer Library

![Apple ADC-inspired theme with a brushed toolbar, chapter picker, and centered reading column](screenshots/apple-adc.png)

### Qt Assistant

![Qt Assistant-inspired theme with a document tab, desktop toolbar, and a docked contents pane on the right](screenshots/qt-assistant.png)

### Valve Developer Community

![Valve Developer Community-inspired theme with a wiki sidebar and an inline page outline](screenshots/gamedev-source.png)

### Microsoft Learn

![Microsoft Learn-inspired theme with a topic tree, article, and separate page outline](screenshots/microsoft-learn.png)

### Apple DocC

![Apple DocC-inspired theme with a dark project header and spacious reference page](screenshots/apple-docc.png)

### Qt Documentation

![Modern Qt-inspired theme with a green header and a reference outline](screenshots/qt-docs.png)

### Docco

![Docco-inspired page with explanations aligned beside code](screenshots/docco.png)

### RFC Editor

![RFC Editor-inspired specification with an abstract and numbered outline](screenshots/rfc-editor.png)

### SQLite

![SQLite-inspired reference page showing a SQL syntax diagram](screenshots/sqlite.png)

### Smalltalk Browser

![Smalltalk-inspired browser with a row of navigation panes above the reference page](screenshots/smalltalk-browser.png)

### Common Lisp HyperSpec

![HyperSpec-inspired reference with a compact alphabetical page index](screenshots/hyperspec.png)

### CTAN Catalog

![CTAN-inspired entry with a beveled toolbar and a package details panel](screenshots/ctan-catalog.png)
