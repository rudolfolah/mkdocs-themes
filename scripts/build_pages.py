import argparse
from html import escape
from importlib.metadata import distribution
from pathlib import Path

import yaml
from mkdocs.commands.build import build
from mkdocs.config import load_config


def main():
    parser = argparse.ArgumentParser(description='Build the MkDocs theme gallery.')
    parser.add_argument('output', type=Path)
    parser.add_argument('--site-url', required=True, help='Public URL of the gallery root')
    args = parser.parse_args()

    example = Path(__file__).resolve().parents[1] / 'example' / 'mkdocs.yml'
    theme_config = yaml.safe_load(example.read_text(encoding='utf-8'))['theme']
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    themes = sorted(entry.name for entry in distribution('mkdocs-classic-themes').entry_points
                    if entry.group == 'mkdocs.themes')
    for theme in themes:
        config = load_config(
            config_file=str(example),
            site_dir=str(output / theme),
            site_url=f'{args.site_url.rstrip("/")}/{theme}/',
            theme=dict(theme_config, name=theme),
            strict=True,
        )
        build(config)

    links = '\n'.join(f'<li><a href="{escape(theme)}/">{escape(theme)}</a></li>' for theme in themes)
    (output / 'index.html').write_text(f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>MkDocs theme gallery</title>
  <style>
    body {{ max-width: 54rem; margin: 2rem auto; padding: 0 1rem; font: 1rem/1.6 system-ui, sans-serif; }}
    ul {{ columns: 12rem; padding-inline-start: 1.25rem; }}
    li {{ break-inside: avoid; }}
  </style>
</head>
<body>
  <main>
    <h1>MkDocs theme gallery</h1>
    <p>The same example documentation, built with each theme. Choose a theme to try it.</p>
    <ul>
      {links}
    </ul>
  </main>
</body>
</html>
''', encoding='utf-8')


if __name__ == '__main__':
    main()
