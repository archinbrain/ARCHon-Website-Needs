"""Extract source-only SEO evidence from an approved local HTML file. No network."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from datetime import datetime, timezone

MAX_BYTES = 5 * 1024 * 1024
FIELDS = ('titles', 'descriptions', 'robots', 'canonicals', 'headings', 'json_ld', 'images', 'links')


class SourceParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_head = False
        self.collect = None
        self.chunks = []
        self.titles = []
        self.descriptions = []
        self.robots = []
        self.canonicals = []
        self.headings = []
        self.json_ld = []
        self.images = {'total': 0, 'missing_alt_attribute': 0, 'empty_alt_attribute': 0}
        self.links = {'anchors': 0, 'with_href': 0}
        self.ignored = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'head':
            self.in_head = True
        if tag in ('script', 'style'):
            if tag == 'script' and (a.get('type') or '').strip().lower().split(';')[0] == 'application/ld+json':
                self.collect, self.chunks = 'json_ld', []
            else:
                self.ignored = tag
            return
        if self.ignored or self.collect == 'json_ld':
            return
        if self.in_head and tag == 'title':
            self.collect, self.chunks = 'title', []
        elif tag in ('h1','h2','h3','h4','h5','h6'):
            self.collect, self.chunks = tag, []
        elif self.in_head and tag == 'meta':
            name = (a.get('name') or '').lower().strip()
            if name == 'description':
                self.descriptions.append(a.get('content') or '')
            elif name in ('robots', 'googlebot', 'bingbot'):
                self.robots.append({'agent': name, 'content': a.get('content') or ''})
        elif self.in_head and tag == 'link' and 'canonical' in (a.get('rel') or '').lower().split():
            self.canonicals.append(a.get('href') or '')
        if tag == 'img':
            self.images['total'] += 1
            if 'alt' not in a:
                self.images['missing_alt_attribute'] += 1
            elif not (a['alt'] or '').strip():
                self.images['empty_alt_attribute'] += 1
        if tag == 'a':
            self.links['anchors'] += 1
            if (a.get('href') or '').strip():
                self.links['with_href'] += 1

    def handle_endtag(self, tag):
        if self.ignored:
            if tag == self.ignored:
                self.ignored = None
            return
        mode = self.collect
        if mode and ((mode == 'json_ld' and tag == 'script') or mode == tag):
            text = ''.join(self.chunks)
            if mode == 'json_ld':
                try:
                    value = json.loads(text)
                    self.json_ld.append({'syntax': 'valid_json', 'value': value})
                except json.JSONDecodeError as e:
                    self.json_ld.append({'syntax': 'invalid_json', 'line': e.lineno, 'column': e.colno})
            elif mode == 'title':
                self.titles.append(' '.join(text.split()))
            else:
                self.headings.append({'level': int(mode[1]), 'text': ' '.join(text.split())})
            self.collect, self.chunks = None, []
        if tag == 'head':
            self.in_head = False

    def handle_data(self, text):
        if self.collect and not self.ignored:
            self.chunks.append(text)


def snapshot(raw, url):
    if len(raw) > MAX_BYTES:
        raise ValueError('HTML input exceeds the 5 MiB local extraction limit')
    parsed = urlsplit(url)
    if parsed.scheme not in ('http','https') or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError('Use an exact HTTP(S) URL without embedded credentials')
    parser = SourceParser()
    # Saved captures must be UTF-8; do not silently guess a response charset.
    parser.feed(raw.decode('utf-8-sig'))
    parser.close()
    result = {'format': 'seo-source-snapshot-v1', 'requested_url': url,
              'observed_at_utc': datetime.now(timezone.utc).isoformat(),
              'source_sha256': hashlib.sha256(raw).hexdigest(), 'source_bytes': len(raw),
              'evidence_level': 'saved_html_source_only',
              'not_checked': ['http_status_headers', 'rendered_dom', 'link_targets', 'robots_txt',
                              'schema_feature_eligibility', 'stored_index', 'field_performance'],
              'index_status': None}
    result.update({f: getattr(parser, f) for f in FIELDS})
    # Resolve against requested URL only, not untrusted HTML base; retain raw canonicals.
    result['canonicals'] = [{'raw': x, 'resolved_against_requested_url': urljoin(url, x)} for x in parser.canonicals]
    return result


def compare(previous, current):
    if previous.get('format') != current['format'] or previous.get('requested_url') != current['requested_url']:
        raise ValueError('Compare snapshots of the same format and exact requested URL')
    return {'interpretation': 'observed_changes_require_intent_review',
            'source_bytes_changed': previous.get('source_sha256') != current['source_sha256'],
            'changes': {f: {'before': previous.get(f), 'current': current[f]}
                        for f in FIELDS if previous.get(f) != current[f]}}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('html', type=Path)
    cli.add_argument('--url', required=True)
    cli.add_argument('--output', required=True, type=Path)
    cli.add_argument('--compare', type=Path)
    args = cli.parse_args()
    try:
        # Bound before read as well as inside the reusable API.
        if args.html.stat().st_size > MAX_BYTES:
            raise ValueError('HTML input exceeds the 5 MiB local extraction limit')
        result = snapshot(args.html.read_bytes(), args.url)
        if args.compare:
            if args.compare.stat().st_size > MAX_BYTES * 2:
                raise ValueError('Baseline exceeds the local snapshot limit')
            result['comparison'] = compare(json.loads(args.compare.read_bytes()), result)
        # Exclusive create avoids replacing captures, baselines or existing evidence.
        with args.output.open('x', encoding='utf-8', newline='\n') as out:
            json.dump(result, out, indent=2, ensure_ascii=False)
            out.write('\n')
        print(json.dumps({'output': str(args.output), 'source_sha256': result['source_sha256'],
                          'evidence_level': result['evidence_level'], 'network_requests': 0}))
    except (ValueError, OSError) as e:
        cli.exit(2, str(e) + '\n')


if __name__ == '__main__':
    main()
