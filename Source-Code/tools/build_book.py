"""Rebuild the SIESTA book layout and search index with Python 3.9+ and lxml."""
from pathlib import Path
from html import escape
from lxml import html
import json
import posixpath
import re

repo = Path(__file__).resolve().parents[2]
source = 'Source-Code/'
cases = 'SIESTA-lyh-example/'
site = 'https://yihui-l.github.io/SIESTA-websites/'
home = 'index.html'
knowledge = source + 'index.html'
record = source + 'changes.html'
case_index = cases + 'index.html'
search = source + 'search.html'
parameters = source + 'parameters.html'
site_name = 'SIESTA 三维 MHD 平衡手册'

groups = [
    ('使用手册', knowledge, [
        ('坐标网格与边界', source+'geometry.html'),
        ('静态平衡与能量变分', source+'physics.html'),
        ('理想迭代与人工电阻', source+'iteration.html'),
        ('输入、检查点与输出', source+'io.html'),
        ('输入参数表', parameters),
        ('编译与运行', source+'run.html'),
    ]),
    ('SIESTA-lyh 改动记录', record, [
        ('平衡演化与预条件器', record+'#evolution'),
        ('网格与坐标变换', source+'mesh-changes.html'),
        ('输入、重启与输出', source+'io-changes.html'),
        ('CPU 与混合并行', source+'parallel.html'),
        ('测试与诊断工具', source+'tests.html'),
        ('验证范围', source+'verification.html'),
    ]),
    ('算例', case_index, [
        ('W7-X EIM 四组对照', case_index),
        ('W7-X 0.8% β · 固定边界', cases+'beta008-fixed.html'),
        ('W7-X 0.8% β · 自由边界', cases+'beta008-free.html'),
        ('W7-X 约 5% β · 固定边界', cases+'beta5-fixed.html'),
        ('W7-X 约 5% β · 自由边界', cases+'beta5-free.html'),
    ]),
]
titles = {home: site_name, knowledge: '使用手册', record: 'SIESTA-lyh 改动记录', case_index: '算例', search: '搜索手册'}
for group, landing, links in groups:
    for label, link in links:
        titles.setdefault(link.split('#')[0], label)
descriptions = {
    source+'geometry.html': '从 VMEC 的几何映射和交错径向网格，理解固定边界与自由边界各自约束的位置。',
    source+'physics.html': '从静态 MHD 力平衡和能量的一阶变分，得到理想位移所对应的力。',
    source+'iteration.html': '沿一轮求解追踪线性位移、非线性力残差与步长选择，再看人工电阻如何改变磁拓扑。',
    source+'io.html': '按运行模式准备 namelist、VMEC 平衡和外部磁场，辨认检查点、日志和剖面的写出条件。',
    parameters: '逐项查看 &SIESTA_INFO 的参数类型、默认值、取值范围和相互约束，按参数名或用途筛选。',
    source+'run.html': '编译 Fortran 求解器，选择 MPI 进程与 OpenMP 线程，核查启动命令。',
}
legacy = {'physics':'physics.html#physics','physics-title':'physics.html#physics-title','ipo':'io.html#ipo','run':'run.html#run','changes':'changes.html#changes','evolution':'changes.html#evolution','mesh':'mesh-changes.html#mesh','io-changes':'io-changes.html#io-changes','parallel':'parallel.html#parallel','tests':'tests.html#tests','verification':'verification.html#verification'}

def relative(page, dest):
    path, mark, frag = dest.partition('#')
    base = posixpath.relpath(path, posixpath.dirname(page) or '.')
    if base.endswith('index.html'):
        base = base[:-10] or './'
    return base + (mark + frag if mark else '')

def link(page, dest, label, attrs=''):
    return f'<a href="{escape(relative(page,dest),quote=True)}"{attrs}>{escape(label)}</a>'

def reading(page, rows):
    return '<dl class="reading-list">' + ''.join(f'<div><dt>{link(page,addr,label)}</dt><dd>{escape(info)}</dd></div>' for label, addr, info in rows) + '</dl>'

def navigation(page):
    sections = []
    for name, landing, links in groups:
        items = []
        for label, dest in links:
            active = dest.partition('#')[0] == page
            items.append('<li>'+link(page,dest,label,' aria-current="page"' if active else '')+'</li>')
        sections.append('<section><h2>'+link(page,landing,name)+'</h2><ul>'+''.join(items)+'</ul></section>')
    mark = '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.55" aria-hidden="true"><g transform="rotate(-20 24 24)"><path d="M3.5 25c0-7 7-15 18-17 12-2 22 4 23 13 1 9-10 17-23 17C11 38 4 33 3.5 25Z"/><path d="M10 25c0-6 5-11 13-12 9-2 16 2 16 9 0 7-7 11-16 12-7 0-13-3-13-9Z"/><path d="M17 25c-1-4 3-7 7-8 5-1 10 1 10 5 0 4-5 7-10 7-4 0-7-1-7-4Z"/><circle cx="25" cy="23" r="1.4" fill="currentColor"/></g></svg>'
    return (f'<aside class="doc-sidebar sidebar" id="doc-sidebar" aria-label="手册目录"><div class="side-head">'
            f'<a class="side-brand" href="{relative(page,home)}">{mark}<span>SIESTA <small>三维 MHD 平衡手册</small></span></a>'
            f'<form class="side-search" role="search" action="{relative(page,search)}" method="get">'
            '<input type="search" name="q" placeholder="搜索方程、参数或算例" aria-label="搜索全部文档" required></form></div>'
            '<nav class="side-toc" aria-label="全站目录">'+''.join(sections)+'</nav></aside>')

contents = {home: '<div class="cover"><p>SIESTA 从 VMEC 平衡出发，在给定的三维网格上迭代求解磁力与压强梯度的平衡。启用人工电阻时，磁场线可以改变连接关系，形成磁岛。背景网格保留 VMEC 的几何，演化后的磁场可以穿过原有磁面。</p></div>' +
    reading(home,[('使用手册', knowledge,'从坐标网格和边界条件读起，推导力平衡方程，追踪理想位移和电阻子步，再查看运行需要的输入文件。'),
                  ('SIESTA-lyh 改动记录', record,'按求解环节查阅维护版对平衡迭代、网格、输入输出和并行计算的修订，以及定向测试覆盖的范围。'),
                  ('算例',case_index,'比较 W7-X EIM 的 0.8% 与约 5% β 平衡在固定、自由边界下的四次计算，查看力残差、庞加莱截面、压强、电流及归档检查点。')]),
    knowledge: '<div id="overview" class="cover"><p>先确定 VMEC 参考面、自由等离子体边缘与计算壁的位置，再沿力平衡方程、位移更新和收敛判据阅读求解过程。</p></div>'+
    reading(knowledge,[(label,addr,descriptions[addr]) for label,addr in groups[0][2]]),
    search: '''<p>输入方程名、文件名、参数或算例名称。多个关键词可用空格分隔。</p>
<form class="toolbar" id="doc-search" role="search"><label for="doc-query">关键词</label><input type="search" id="doc-query" name="q" placeholder="例如 PCHELMS、ETA_FACTOR、庞加莱"></form>
<p id="doc-search-status" role="status" aria-live="polite"></p><ul class="search-items" id="doc-search-items"></ul>
<noscript><p>搜索需要 JavaScript。你也可以从左侧目录直接打开章节。</p></noscript>'''}
for page in titles:
    if page in contents:
        continue
    # The HTML inside each chapter is the editable source. Preserve MathML
    # verbatim, and regenerate the common navigation and search separately.
    old = (repo/page).read_text()
    match = re.search(r'<main class="document" id="main"><h1>.*?</h1>(.*?)</main>',old,re.S)
    if not match:
        raise ValueError(f"Missing chapter body in {page}")
    contents[page] = match.group(1).strip()


# Check the editable chapter against the public source copy when available.
# The deployable gh-pages tree omits the Fortran sources.
def check_parameters(body):
    fragment = html.fragment_fromstring(body, create_parent='article')
    rows = fragment.xpath('//tr[@data-param]')
    names = [row.get('data-param') for row in rows]
    if not names or len(names) != len(set(names)):
        raise ValueError('Empty or duplicate SIESTA_INFO parameter rows')
    sources = repo / source / 'SIESTA-lyh' / 'Sources'
    if not sources.is_dir():
        return
    reader = (sources / 'siesta_namelist.f90').read_text()
    code = re.sub(r'!.*', '', reader).upper()
    group = re.search(r'NAMELIST\s*/\s*SIESTA_INFO\s*/(.*?)\bCONTAINS\b', code, re.S)
    declared = set(re.findall(r'[A-Z]\w*', group[1]))
    if declared != set(names):
        raise ValueError(f'Parameters differ from SIESTA_INFO: {sorted(declared ^ set(names))}')
    reset = re.search(r'SUBROUTINE\s+siesta_namelist_read\b(.*?)CALL\s+safe_open',
                      reader, re.I | re.S)[1]
    values = {key.upper(): value for key, value in
              re.findall(r'^\s*(\w+)\s*=\s*(\S+)', reset, re.M)}
    shared = (sources / 'shared_data.f90').read_text()
    peak = re.search(r'\bgmres_peak\s*=\s*(\d+)', shared, re.I)[1]
    aliases = {'.TRUE.': 'T', '.FALSE.': 'F', 'GMRES_PEAK': peak}
    for row, name in zip(rows, names):
        raw = values[name]
        if not raw.startswith(("'", '"')):
            raw = raw.upper().removesuffix('_DP')
        shown = row.xpath('string(./td[2]/code)')
        if (shown != aliases.get(raw, raw) or row.get('id') != name.lower()
                or row.xpath('string(./th/a[1]/code)') != name):
            raise ValueError(f'Check default or anchor for {name} in parameters.html')

check_parameters(contents[parameters])
assets = repo/source/'assets'
(assets/'legacy-links.js').write_text('''// Preserve bookmarks to sections of the original single-page manual.
(() => {
  const routes = ''' + json.dumps(legacy, ensure_ascii=False,indent=2) + ''';
  function openSection() {
    const key = location.hash.slice(1);
    if (Object.prototype.hasOwnProperty.call(routes, key)) location.replace(routes[key]);
  }
  window.addEventListener("hashchange", openSection);
  openSection();
})();
''')
for page, content in contents.items():
    bundle = lambda f: relative(page,source+'assets/'+f)
    crumb = [link(page,home,'手册首页')]
    for name,landing,entries in groups:
        if any(url.partition('#')[0] == page for _,url in entries) and page != landing:
            crumb.append(link(page,landing,name))
    if page != home:
        crumb.append(f'<span aria-current="page">{escape(titles[page])}</span>')
    scripts = ''
    if page == search:
        scripts += f'<script defer src="{bundle("search-index.js")}"></script>'
    if page == knowledge:
        scripts += f'<script defer src="{bundle("legacy-links.js")}"></script>'
        fallback = ''.join(f'<li id="{old}"><a href="{escape(dest)}">{escape(titles[source+dest.split("#")[0]])}</a></li>' for old,dest in legacy.items())
        content += '<noscript><h2>原手册章节索引</h2><ul>'+fallback+'</ul></noscript>'
    scripts += f'<script defer src="{bundle("docs-ui.js")}"></script>'
    doc = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(titles[page])}{'' if page==home else ' · SIESTA 手册'}</title><meta name="description" content="{escape(descriptions.get(page,titles[page]+' · '+site_name))}">
<link rel="canonical" href="{site+page.removesuffix('index.html')}"><link rel="stylesheet" href="{bundle('styles.css')}">{scripts}</head>
<body><a class="skip-link" href="#main">跳到正文</a>{navigation(page)}
<div class="doc-body" id="top"><div class="doc-sheet">
<nav class="crumbs" aria-label="面包屑">{'<span aria-hidden="true">›</span>'.join(crumb)}</nav>
<main class="document" id="main"><h1>{escape(titles[page])}</h1>
{content}
</main><footer class="doc-footer">{link(page,home,site_name)}<a href="#top">返回页首</a></footer></div></div></body></html>
'''
    (repo/page).write_text('\n'.join(line.rstrip() for line in doc.splitlines())+'\n')

# The index points to the nearest stable heading or item on the corresponding page.
entries = []
def clean(s):
    return ' '.join(s.split())
def visible(node):
    return clean(''.join(node.itertext()))
for page,body in contents.items():
    if page == search: continue
    fragment = html.fragment_fromstring(body,create_parent='article')
    url = relative(search,page)
    section = next((name for name,landing,links in groups if page==landing or
                    any(page==dest.partition('#')[0] for _,dest in links)), '')
    summary = visible(fragment)[:380]
    if page.startswith(cases+'beta'):
        run_id = Path(page).stem
        summary += ' · ' + run_id + (' · 0.8% beta' if run_id.startswith('beta008') else ' · 5% beta')
    entries.append(dict(section=section,title=titles[page],text=summary,url=url))
    title, anchor, bits = titles[page], '', []
    summary_row = entries[-1]
    def flush():
        if bits and title == titles[page] and not anchor:
            lead = clean(' '.join(bits))
            if lead not in summary_row['text']:
                summary_row['text'] += ' ' + lead
            bits.clear()
        elif bits:
            entries.append(dict(section=section,title=title+' · '+titles[page] if title!=titles[page] else title,
                                text=clean(' '.join(bits)),url=url+('#'+anchor if anchor else '')))
            bits.clear()
    def traverse(node):
        global title, anchor
        if not isinstance(node.tag,str): return
        if page == parameters and node.tag=='tr':
            name = node.get('data-param')
            if name:
                info = ' · '.join(visible(cell) for cell in node.xpath('./td'))
                entries.append(dict(section=section, title=name+' · '+title,
                                    text='输入参数表 · '+info, url=url+'#'+node.get('id')))
            return
        if node.tag=='li' and node.xpath('./h3'):
            for child in node: traverse(child)
            return
        if node.tag in ('h2','h3','h4'):
            flush()
            title = visible(node)
            candidates = [node]+list(node.iterancestors())
            anchor = next((el.get('id') for el in candidates if el.get('id')),'' if node.tag=='h2' else anchor)
        if node.tag in ('p','li','pre','tr','figcaption','dd','dt'):
            bits.append(visible(node))
        else:
            for child in node: traverse(child)
    traverse(fragment)
    flush()
(assets/'search-index.js').write_text('window.SIESTA_SEARCH_INDEX = '+json.dumps(entries,ensure_ascii=False,separators=(',',':'))+';\n')
print(f'Wrote {len(contents)} pages and {len(entries)} search entries.')
