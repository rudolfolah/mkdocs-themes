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
| [`apple-adc`](#apple-adc) | Apple Developer Library archive |
| [`apple-docc`](#apple-docc) | Apple Developer Documentation / DocC |
| [`cppreference`](#cppreference) | C++ reference |
| [`ctan-catalog`](#ctan-catalog) | CTAN package catalog |
| [`docco`](#docco) | Docco annotated source |
| [`doxygen`](#doxygen) | Doxygen HTML |
| [`gamedev-godot`](#gamedev-godot) | Godot documentation |
| [`gamedev-source`](#gamedev-source) | Valve Developer Community wiki |
| [`gamedev-unity`](#gamedev-unity) | Unity Manual |
| [`gamedev-unreal`](#gamedev-unreal) | Unreal Engine documentation |
| [`gnu-info`](#gnu-info) | GNU Info / Texinfo |
| [`haddock`](#haddock) | Haskell Haddock |
| [`hexdocs`](#hexdocs) | Elixir HexDocs |
| [`hyperspec`](#hyperspec) | Common Lisp HyperSpec |
| [`javadoc`](#javadoc) | JDK API documentation |
| [`manpage`](#manpage) | Unix manpage |
| [`microsoft-learn`](#microsoft-learn) | Microsoft Learn |
| [`msdn-classic`](#msdn-classic) | Classic MSDN Library |
| [`perldoc`](#perldoc) | Perl documentation |
| [`php-manual`](#php-manual) | PHP Manual |
| [`pkgsite`](#pkgsite) | Go package documentation |
| [`qt-assistant`](#qt-assistant) | Qt Assistant desktop help |
| [`qt-docs`](#qt-docs) | Modern Qt Documentation |
| [`rfc-editor`](#rfc-editor) | RFC Editor specifications |
| [`rubydoc`](#rubydoc) | RubyDoc.info / YARD |
| [`rustdoc`](#rustdoc) | Rust standard library documentation |
| [`smalltalk-browser`](#smalltalk-browser) | Classic Smalltalk system browser |
| [`sphinx-classic`](#sphinx-classic) | Sphinx Classic |
| [`sqlite`](#sqlite) | SQLite language reference |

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

Browse the [live theme gallery](https://rudolfolah.github.io/mkdocs-themes/).
Each theme serves the same example at its own URL prefix, such as
[`/gnu-info/`](https://rudolfolah.github.io/mkdocs-themes/gnu-info/).

Run the demo from the checkout:

```sh
mkdocs serve -f example/mkdocs.yml
```

Change `theme.name` in `example/mkdocs.yml` to preview the same content in any theme.

## Screenshots

### apple-adc

![Apple ADC-inspired theme with a brushed toolbar, chapter picker, and centered reading column](screenshots/apple-adc.png)

### apple-docc

![Apple DocC-inspired theme with a dark project header and spacious reference page](screenshots/apple-docc.png)

### cppreference

![cppreference theme with a compact utility bar and reference table](screenshots/cppreference.png)

### ctan-catalog

![CTAN-inspired entry with a beveled toolbar and a package details panel](screenshots/ctan-catalog.png)

### docco

![Docco-inspired page with explanations aligned beside code](screenshots/docco.png)

### doxygen

![Doxygen theme with a blue navigation bar and a tree index](screenshots/doxygen.png)

### gamedev-godot

![Godot-inspired theme with a blue search panel and a dark navigation sidebar](screenshots/gamedev-godot.png)

### gamedev-source

![Valve Developer Community-inspired theme with a wiki sidebar and an inline page outline](screenshots/gamedev-source.png)

### gamedev-unity

![Unity Manual-inspired theme with a dark header and a manual sidebar](screenshots/gamedev-unity.png)

### gamedev-unreal

![Unreal Engine-inspired theme with a dark reading pane and separate navigation and outline rails](screenshots/gamedev-unreal.png)

### gnu-info

![GNU Info theme with a monospace node header and an expanded site menu](screenshots/gnu-info.png)

### haddock

![Haddock theme with a purple package header and shaded declarations](screenshots/haddock.png)

### hexdocs

![HexDocs theme with a dark project sidebar and a light reading pane](screenshots/hexdocs.png)

### hyperspec

![HyperSpec-inspired reference with a compact alphabetical page index](screenshots/hyperspec.png)

### javadoc

![Javadoc theme with a steel-blue header and a contents rail](screenshots/javadoc.png)

### manpage

![Manpage theme with monochrome text and a three-part running header and footer](screenshots/manpage.png)

### microsoft-learn

![Microsoft Learn-inspired theme with a topic tree, article, and separate page outline](screenshots/microsoft-learn.png)

### msdn-classic

![MSDN-inspired theme with a compact toolbar and a documented topics tree](screenshots/msdn-classic.png)

### perldoc

![Perldoc-inspired theme with a blue documentation bar and an inline contents list](screenshots/perldoc.png)

### php-manual

![PHP Manual theme with a purple search bar and a manual outline on the right](screenshots/php-manual.png)

### pkgsite

![Go pkgsite theme with a bright blue search header and a package masthead](screenshots/pkgsite.png)

### qt-assistant

![Qt Assistant-inspired window with a left Contents and Search dock beside a tabbed document](screenshots/qt-assistant.png)

### qt-docs

![Qt Docs-inspired reference with a left topic tree and a right search and contents rail](screenshots/qt-docs.png)

### rfc-editor

![RFC Editor-inspired specification with an abstract and numbered outline](screenshots/rfc-editor.png)

### rubydoc

![RubyDoc theme with a breadcrumb and a searchable index](screenshots/rubydoc.png)

### rustdoc

![Rustdoc theme with a gray documentation index and a wide search field](screenshots/rustdoc.png)

### smalltalk-browser

![Smalltalk-inspired browser with a row of navigation panes above the reference page](screenshots/smalltalk-browser.png)

### sphinx-classic

![Sphinx Classic theme with a dark-blue navigation sidebar and a white document column](screenshots/sphinx-classic.png)

### sqlite

![SQLite-inspired reference page showing a SQL syntax diagram](screenshots/sqlite.png)
