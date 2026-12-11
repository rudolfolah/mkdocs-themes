import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urljoin, urlsplit

import pytest
import yaml
from bs4 import BeautifulSoup
from mkdocs.commands.build import build
from mkdocs.config import load_config


EXAMPLE = Path(__file__).resolve().parents[1] / 'example'
THEMES = (
    'gnu-info', 'manpage', 'sphinx-classic', 'rubydoc', 'doxygen', 'javadoc', 'rustdoc', 'pkgsite',
    'cppreference', 'haddock', 'hexdocs', 'php-manual', 'perldoc',
    'gamedev-unity', 'gamedev-godot', 'gamedev-unreal',
    'msdn-classic', 'apple-adc', 'qt-assistant', 'gamedev-source',
    'microsoft-learn', 'apple-docc', 'qt-docs',
    'docco', 'rfc-editor', 'sqlite',
    'smalltalk-browser', 'hyperspec',
    'ctan-catalog',
)


def build_site(tmp_path, theme, *, docs_dir=EXAMPLE / 'docs', **overrides):
    config = yaml.safe_load((EXAMPLE / 'mkdocs.yml').read_text(encoding='utf-8'))
    site_dir = tmp_path / 'site'
    config['theme']['name'] = theme
    config.update(docs_dir=str(docs_dir), site_dir=str(site_dir), **overrides)
    config_file = tmp_path / 'mkdocs.yml'
    config_file.write_text(yaml.safe_dump(config), encoding='utf-8')
    build(load_config(config_file=str(config_file), strict=True))
    return site_dir


def parse(site, path):
    return BeautifulSoup((site / path).read_text(encoding='utf-8'), 'html.parser')


@pytest.mark.parametrize('theme', THEMES)
def test_theme_rendering(tmp_path, theme):
    site = build_site(tmp_path, theme)
    home = parse(site, 'index.html')
    install = parse(site, 'guide/install/index.html')
    usage = parse(site, 'guide/usage/index.html')
    reference = parse(site, 'reference/index.html')
    search = parse(site, 'search.html')
    error = parse(site, '404.html')

    assert home.select_one('meta[name=description]')['content']
    assert usage.select_one('meta[name=author]')['content']
    assert usage.select_one('link[rel=canonical]')['href'] == 'https://example.org/guide/usage/'
    assert usage.select_one('link[rel=icon]')['href'] == '../../diagram.svg'
    headings = usage.select('main h1')
    assert len(headings) == 1 and headings[0].get_text(strip=True).startswith('SYNOPSIS')
    assert 'quixotic' in usage.main.get_text()
    assert len(install.select('.page-toc li li li a[href="#python-mkdocs-requirements"]')) == 1
    assert install.select_one('.page-toc a[href="#python-mkdocs-requirements"]').text == 'Python & MkDocs requirements'
    assert install.select_one('.page-toc li li li li a[href="#install-in-a-virtual-environment"]')

    assert (site / 'css/theme.css').is_file()
    assert usage.select_one('link[rel=stylesheet][href="../../css/theme.css"]')
    assert usage.select_one('link[rel=stylesheet][href="../../extra.css"]')
    assert usage.select_one('script[src="../../extra.js"]')
    index = json.loads((site / 'search/search_index.json').read_text(encoding='utf-8'))
    assert any(doc['location'] == 'guide/usage/' and 'quixotic' in doc['text'] for doc in index['docs'])
    for document in (home, install, usage, reference, search, error):
        for asset in document.select('link[rel~=stylesheet], link[rel~=preconnect], '
                                     'link[rel~=dns-prefetch], link[rel=icon], script[src], img[src]'):
            url = urlsplit(asset.get('href') or asset['src'])
            assert not url.scheme and not url.netloc
            assert not any(name in url.path.lower() for name in ('material', 'bootstrap'))

    navigation = usage.select_one('.site-nav')
    current, = navigation.select('[aria-current=page]')
    assert current.text == 'Usage'
    assert [label.text for label in navigation.select('li.active > span')] == ['Guide', 'Commands']
    assert navigation.select_one('a[href="https://www.mkdocs.org/"]').text == 'MkDocs'
    assert usage.select_one('a[rel=prev]')['href'] == '../install/'
    assert usage.select_one('a[rel=next]')['href'] == '../../reference/'
    top = usage.select_one('.top-link')['href']
    assert urljoin('/demo/guide/usage/', top) == '/demo/'
    assert not home.select_one('a[rel=prev]')
    assert not reference.select_one('a[rel=next]')

    form = usage.select_one('form[role=search][method=get][action="../../search.html"]')
    field = form.select_one('input[name=q]')
    assert form.find('label', attrs={'for': field['id']}).get_text(strip=True)
    assert search.select_one('input#mkdocs-search-query[name=q]')
    results = search.select_one('#mkdocs-search-results')
    assert results['data-no-results-text'] == 'No results found'
    assert results.get_text(strip=True) == 'Searching...'
    base_url, = (match[1] for script in search.select('script:not([src])')
                 if (match := re.fullmatch(r'\s*var base_url = (.+);\s*', script.get_text())))
    assert urljoin('/demo/search.html', json.loads(base_url).rstrip('/') + '/search/') == '/demo/search/'
    assert error.main.h1.get_text(strip=True) == '404'
    assert 'Page not found' in error.main.get_text()
    for document in (search, error):
        assert not document.select('.page-toc, a[rel=prev], a[rel=next]')

    if theme == 'gnu-info':
        assert home.select_one('details.site-menu[open]')
        assert usage.select_one('details.site-menu:not([open])')
        assert usage.select_one('.node-line .up-link')['href'] == '../install/'
        assert reference.select_one('.node-line .up-link')['href'] == '../guide/install/'
        assert not search.select_one('.node-line') and not error.select_one('.node-line')
    elif theme == 'manpage':
        for document, label, manual in (
            (usage, 'USAGE(5)', 'User Commands Manual'),
            (install, 'INSTALL(1)', 'General Commands Manual'),
            (search, 'SEARCH(1)', 'General Commands Manual'),
            (error, '404(1)', 'General Commands Manual'),
        ):
            assert [part.text for part in document.select('.running-head > span')] == [label, manual, label]
            assert [part.text for part in document.select('.running-foot > span')] == [manual, label]
            time = document.select_one('.running-foot time')
            assert date.fromisoformat(time['datetime']).isoformat() == time.text
    elif theme == 'sphinx-classic':
        assert usage.select_one('aside .site-nav')
        assert usage.select_one('aside .page-toc')
        assert usage.select_one('aside form[role=search]')
    elif theme == 'docco':
        annotated = parse(site, 'annotated/index.html')
        first, second = annotated.select('main .docco-row')
        assert first.select_one('.docco-prose h2#normalize-the-name')
        assert 'name.strip()' in first.select_one('.docco-code pre code').get_text()
        assert second.select_one('.docco-prose h2#choose-a-fallback')
        assert 'return name or "Untitled"' in second.select_one('.docco-code pre code').get_text()
    elif theme == 'rfc-editor':
        abstract = 'MkDocs theme configuration and handling of long lines in <pre> blocks.'
        assert reference.select_one('.abstract p').get_text() == abstract
        assert not any(document.select_one('.abstract') for document in (usage, search, error))
    elif theme == 'smalltalk-browser':
        peers = usage.select('.section-pages a[href]')
        assert [(link.get_text(strip=True), urljoin('/guide/usage/', link['href'])) for link in peers] == [
            ('Install', '/guide/install/'), ('Usage', '/guide/usage/'),
        ]
        assert not any(document.select_one('.section-pages') for document in (home, reference, search, error))
    elif theme == 'hyperspec':
        entries = usage.select('.symbol-index a[href]:not([href^="#"])')
        assert [(link.get_text(strip=True), urljoin('/guide/usage/', link['href'])) for link in entries] == [
            ('Home', '/'), ('Install', '/guide/install/'),
            ('Preview script', '/packages/preview-script/'), ('Preview stylesheet', '/packages/preview-style/'),
            ('Reference', '/reference/'), ('Usage', '/guide/usage/'),
        ]


def test_hyperspec_index_preserves_titles_and_destinations(tmp_path):
    site = build_site(tmp_path, 'hyperspec', nav=[
        {'alpha': 'index.md'}, {'Beta': 'guide/install.md'},
        {'alpha': 'guide/usage.md'}, {'(Reference)': 'reference.md'},
    ])
    entries = parse(site, 'index.html').select('.symbol-index .index-entries a')
    assert [(link.text, urljoin('/', link['href'])) for link in entries] == [
        ('(Reference)', '/reference/'), ('alpha', '/'), ('alpha', '/guide/usage/'), ('Beta', '/guide/install/'),
    ]


def test_ctan_catalog_lists_only_packages_and_renders_optional_details(tmp_path):
    site = build_site(tmp_path, 'ctan-catalog')
    home = parse(site, 'index.html')
    assert [(link.text, link['href']) for link in home.select('#package-index li > a')] == [
        ('Preview script', 'packages/preview-script/'), ('Preview stylesheet', 'packages/preview-style/'),
    ]
    style = parse(site, 'packages/preview-style/index.html')
    assert [(row.th.text, row.td.text) for row in style.select('.package-details tr')] == [
        ('Version', '0.1.0'), ('License', 'Example license'), ('Maintainer', 'Classic Theme Demo contributors'),
    ]
    download = style.select_one('.package-details a[download]')
    assert urljoin('/demo/packages/preview-style/', download['href']) == '/demo/extra.css'
    script = parse(site, 'packages/preview-script/index.html')
    assert not script.select('.package-details tr, .package-download')
    for path in ('guide/usage/index.html', 'search.html', '404.html'):
        assert not parse(site, path).select('#package-index, .package-details')


def test_ctan_download_accepts_web_urls_but_omits_other_schemes(tmp_path):
    docs = tmp_path / 'docs'
    docs.mkdir()
    (docs / 'index.md').write_text('# Home\n', encoding='utf-8')
    for name, url in [('web', 'https://example.org/package.zip'), ('mail', 'mailto:author@example.org')]:
        (docs / f'{name}.md').write_text(f'---\npackage:\n  download: {url}\n---\n# {name}\n', encoding='utf-8')
    site = build_site(tmp_path, 'ctan-catalog', docs_dir=docs, nav=['index.md', 'web.md', 'mail.md'],
                      extra_css=[], extra_javascript=[])
    link = parse(site, 'web/index.html').select_one('.package-download')
    assert link['href'] == 'https://example.org/package.zip' and not link.has_attr('download')
    assert not parse(site, 'mail/index.html').select_one('.package-details')


@pytest.mark.parametrize('theme', THEMES)
def test_theme_without_search_or_navigation(tmp_path, theme):
    site = build_site(
        tmp_path, theme, plugins=[], nav=None, not_in_nav='*.md',
        markdown_extensions=[{'toc': {'toc_depth': '6-6'}}],
    )
    assert not (site / 'search.html').exists()
    assert not (site / 'search/search_index.json').exists()
    for path in ('index.html', 'guide/usage/index.html', '404.html'):
        document = parse(site, path)
        assert not document.select('form[role=search], #mkdocs-search-query, #mkdocs-search-results')
        assert not document.select('script[src$="search/main.js"], .site-nav, .page-toc, .section-pages, .symbol-index')
    usage = parse(site, 'guide/usage/index.html')
    link = usage.select_one('.top-link')
    assert urljoin('/demo/guide/usage/', link['href']).rstrip('/') == '/demo'
