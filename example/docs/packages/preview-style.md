---
package:
  summary: A tiny CSS example for testing whether MkDocs loads a site's extra styles.
  version: "0.1.0"
  license: Example license
  maintainer: Classic Theme Demo contributors
  download: extra.css
---

# Preview stylesheet

This sample catalog entry points to the stylesheet used by the demo site. The
version and license fields illustrate where package metadata appears.

## Usage

Add the stylesheet to a site's docs directory and reference it from
`mkdocs.yml`:

~~~yaml
extra_css:
  - extra.css
~~~

## What it does

The stylesheet sets the `--extra-css-probe` custom property on the document
body. Read that property in your browser's developer tools to check whether
MkDocs loaded the file.
