#!/usr/bin/env python3
"""Regenerate index.html (linked list of all archive files). Run from repo root: python3 scripts/generate-index.py"""
import os, html, urllib.parse
SKIP_DIRS = {'.git', 'docs', '.claude', 'scripts'}
SKIP_FILES = {'index.html', 'README.md', 'AGENTS.md', 'CLAUDE.md', '.gitignore'}
BADGE = {  # ext: (label, tailwind classes)
    'pdf': ('PDF', 'bg-red-100 text-red-700'),
    'docx': ('DOCX', 'bg-blue-100 text-blue-700'),
    'odt': ('ODT', 'bg-sky-100 text-sky-700'),
    'xlsx': ('XLSX', 'bg-green-100 text-green-700'),
}
def size(n):
    return f'{n/1048576:.1f} MB' if n >= 1048576 else f'{max(1, round(n/1024))} KB'
groups = {}
for d, ds, fs in os.walk('.'):
    ds[:] = sorted(x for x in ds if x not in SKIP_DIRS)
    for f in fs:
        p = os.path.relpath(os.path.join(d, f), '.')
        if p in SKIP_FILES or f.startswith('.~lock'):
            continue
        groups.setdefault(os.path.dirname(p), []).append(f)
total = sum(len(v) for v in groups.values())
o = ['<!DOCTYPE html>', '<html lang="en"><head><meta charset="utf-8">',
     '<meta name="viewport" content="width=device-width,initial-scale=1">',
     '<title>B.Sc Eng. in CSE, NU 2017-18 - Files</title>',
     '<script src="https://cdn.tailwindcss.com"></script></head>',
     '<body class="bg-slate-50 text-slate-800"><main class="max-w-4xl mx-auto px-4 py-8">',
     '<h1 class="text-3xl font-bold">This is just files</h1>',
     f'<p class="text-slate-600 mt-1">B.Sc Eng. in CSE from NU, session 2017-18 &middot; {total} files</p>',
     '<input id="q" type="search" placeholder="Search files..." class="mt-4 w-full rounded-lg border border-slate-300 px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400">']
for g in sorted(groups):
    o.append(f'<section class="grp mt-6"><h2 class="font-semibold text-lg border-b border-slate-300 pb-1">{html.escape(g)}</h2><ul class="mt-2 divide-y divide-slate-200 bg-white rounded-lg shadow-sm">')
    for f in sorted(groups[g]):
        path = g + '/' + f
        ext = f.rsplit('.', 1)[-1].lower()
        label, cls = BADGE.get(ext, (ext.upper(), 'bg-slate-100 text-slate-700'))
        dl = '' if ext == 'pdf' else ' download'
        o.append(f'<li class="item"><a href="{urllib.parse.quote(path)}"{dl} class="flex items-center gap-3 px-3 py-2 hover:bg-blue-50">'
                 f'<span class="text-xs font-bold rounded px-2 py-0.5 {cls}">{label}</span>'
                 f'<span class="flex-1 break-words">{html.escape(f)}</span>'
                 f'<span class="text-xs text-slate-500 whitespace-nowrap">{size(os.path.getsize(path))}</span></a></li>')
    o.append('</ul></section>')
o.append('''</main><script>
const q=document.getElementById('q');
q.addEventListener('input',()=>{const t=q.value.toLowerCase();
document.querySelectorAll('.item').forEach(i=>i.hidden=!i.textContent.toLowerCase().includes(t));
document.querySelectorAll('.grp').forEach(g=>g.hidden=![...g.querySelectorAll('.item')].some(i=>!i.hidden));});
</script></body></html>''')
open('index.html', 'w').write('\n'.join(o) + '\n')
print(total, 'files listed')
