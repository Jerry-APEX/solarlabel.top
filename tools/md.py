"""Tiny Markdown -> HTML converter (no dependencies).
Supports: front matter, # headings, paragraphs, - / 1. lists, > quotes, | tables |,
**bold**, *italic*, `code`, [links](url), ![img](src)."""
import re, html

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'!\[([^\]]*)\]\(([^)\s]+)\)', r'<img src="\2" alt="\1" loading="lazy">', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', r'<a href="\2">\1</a>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', t)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    return t

def slug(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

def front_matter(src):
    meta = {}
    if src.startswith('---'):
        _, fm, body = src.split('---', 2)
        for line in fm.strip().splitlines():
            if ':' in line:
                k, v = line.split(':', 1)
                meta[k.strip()] = v.strip().strip('"')
        return meta, body.strip()
    return meta, src

def convert(src):
    """Return (html, faq_pairs, headings). FAQ pairs are taken from '### Q?' + following paragraph
    inside a '## FAQ' / '## Frequently asked questions' section."""
    lines = src.splitlines()
    out, i, faq, heads = [], 0, [], []
    in_faq = False
    pending_q = None
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1; continue
        m = re.match(r'^(#{2,4})\s+(.*)', s)
        if m:
            lvl, txt = len(m.group(1)), m.group(2)
            if lvl == 2:
                in_faq = txt.lower().startswith(('faq', 'frequently'))
                heads.append(txt)
            if in_faq and lvl == 3:
                pending_q = txt
            out.append(f'<h{lvl} id="{slug(txt)}">{inline(txt)}</h{lvl}>'); i += 1; continue
        if s.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')]); i += 1
            hdr, body = rows[0], [r for r in rows[1:] if not re.match(r'^:?-{2,}', r[0] or '--')]
            h = '<div class="tblwrap"><table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in hdr) + '</tr></thead><tbody>'
            h += ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in body)
            out.append(h + '</tbody></table></div>'); continue
        if re.match(r'^(-|\*|\d+\.)\s', s):
            ordered = bool(re.match(r'^\d+\.', s))
            items = []
            while i < len(lines) and re.match(r'^(-|\*|\d+\.)\s', lines[i].strip()):
                items.append(re.sub(r'^(-|\*|\d+\.)\s+', '', lines[i].strip())); i += 1
            tag = 'ol' if ordered else 'ul'
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + f'</{tag}>'); continue
        if s.startswith('>'):
            q = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                q.append(lines[i].strip()[1:].strip()); i += 1
            out.append('<blockquote>' + inline(' '.join(q)) + '</blockquote>'); continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#{2,4}\s|\||>|-\s|\*\s|\d+\.\s)', lines[i].strip()):
            para.append(lines[i].strip()); i += 1
        p = ' '.join(para)
        if pending_q:
            faq.append((pending_q, re.sub(r'<[^>]+>', '', inline(p)))); pending_q = None
        out.append(f'<p>{inline(p)}</p>')
    return '\n'.join(out), faq, heads
