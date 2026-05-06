# -*- coding: utf-8 -*-
import json
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('spirits.json', 'r', encoding='utf-8') as f:
    spirits = json.load(f)

ELEMENT_COLORS = {
    '普通': '168,168,168',
    '草': '78,188,115',
    '火': '219,85,37',
    '水': '106,169,254',
    '光': '79,192,255',
    '地': '178,136,66',
    '冰': '126,214,218',
    '龙': '95,70,189',
    '电': '243,195,0',
    '毒': '148,85,168',
    '虫': '168,184,32',
    '武': '191,52,46',
    '翼': '139,109,210',
    '萌': '236,120,168',
    '幽': '112,88,152',
    '恶': '112,88,80',
    '机械': '64,203,169',
    '幻': '255,122,172',
}

def get_element_color(element):
    primary = element.split(',')[0].strip()
    return ELEMENT_COLORS.get(primary, '128,128,128')

single_elements = sorted(set(e.strip() for s in spirits for e in s['element'].split(',')))

# Build spirit cards HTML
cards_html = []
for s in spirits:
    color = s.get('color', get_element_color(s['element']))
    form_label = ''
    if s.get('form') == '地区形态':
        form_label = '<span class="form-badge region">地区</span>'
    elif s.get('form') == '首领形态':
        form_label = '<span class="form-badge boss">首领</span>'

    variant_badge = ''
    if s.get('has_variant') == '是':
        variant_badge = '<span class="variant-dot" title="有异色形态"></span>'

    img_src = s.get('local_image', '')

    card = f'''<div class="spirit-card" data-type="{s['type']}" data-element="{s['element']}" data-form="{s.get('form','原始形态')}" data-region="{str(s.get('is_region',False)).lower()}" data-variant="{s.get('has_variant','否')}" data-number="{s['number']}" data-name="{s['name']}">
  <div class="card-inner" style="--card-color: rgba({color});">
    <div class="card-shadow"></div>
    <div class="card-number">NO.{s['number']:03d}</div>
    <div class="card-name">{s['name']}{variant_badge}</div>
    {form_label}
    <div class="card-image">
      <img src="{img_src}" alt="{s['name']}" loading="lazy" onerror="this.style.display='none'">
    </div>
    <div class="card-element">{s['element']}</div>
  </div>
</div>'''
    cards_html.append(card)

# Build element filter buttons
element_btns = ''.join(f'<button class="filter-btn" data-value="{e}">{e}</button>' for e in single_elements)

html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>洛克王国手游 - 精灵图鉴</title>
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}

  :root {{
    --bg-primary: #0f1923;
    --bg-secondary: #1a2634;
    --bg-card: #ffffff;
    --text-primary: #e8edf2;
    --text-secondary: #8899aa;
    --accent: #4fc0ff;
    --border: #2a3a4a;
  }}

  body {{
    font-family: "Microsoft YaHei", "PingFang SC", sans-serif;
    background: var(--bg-primary);
    color: var(--text-primary);
    min-height: 100vh;
  }}

  .header {{
    background: linear-gradient(135deg, #1a2634 0%, #0f1923 100%);
    border-bottom: 2px solid var(--accent);
    padding: 16px 0;
    text-align: center;
    position: sticky;
    top: 0;
    z-index: 100;
  }}

  .header h1 {{
    font-size: 26px;
    color: var(--accent);
    letter-spacing: 8px;
    text-shadow: 0 0 20px rgba(79,192,255,0.3);
  }}

  .header .subtitle {{
    font-size: 13px;
    color: var(--text-secondary);
    margin-top: 2px;
  }}

  .stats-bar {{
    display: flex;
    justify-content: center;
    gap: 24px;
    padding: 10px 20px;
    background: var(--bg-secondary);
    border-bottom: 1px solid var(--border);
    font-size: 13px;
    color: var(--text-secondary);
    flex-wrap: wrap;
  }}

  .stats-bar .stat-item {{
    display: flex;
    align-items: center;
    gap: 5px;
  }}

  .stats-bar .stat-value {{
    color: var(--accent);
    font-weight: bold;
  }}

  .filter-panel {{
    background: var(--bg-secondary);
    padding: 14px 16px;
    border-bottom: 1px solid var(--border);
  }}

  .filter-row {{
    display: flex;
    align-items: flex-start;
    margin-bottom: 8px;
    gap: 8px;
    flex-wrap: wrap;
  }}

  .filter-row:last-child {{ margin-bottom: 0; }}

  .filter-label {{
    min-width: 64px;
    font-size: 12px;
    color: var(--text-secondary);
    padding-top: 5px;
    flex-shrink: 0;
  }}

  .filter-buttons {{
    display: flex;
    flex-wrap: wrap;
    gap: 5px;
  }}

  .filter-btn {{
    padding: 4px 10px;
    border: 1px solid var(--border);
    border-radius: 14px;
    background: transparent;
    color: var(--text-secondary);
    font-size: 12px;
    cursor: pointer;
    transition: all 0.15s;
    white-space: nowrap;
  }}

  .filter-btn:hover {{
    border-color: var(--accent);
    color: var(--accent);
  }}

  .filter-btn.active {{
    background: var(--accent);
    border-color: var(--accent);
    color: #000;
    font-weight: bold;
  }}

  .search-bar {{
    padding: 10px 16px;
    background: var(--bg-secondary);
    border-bottom: 1px solid var(--border);
    display: flex;
    gap: 10px;
    align-items: center;
  }}

  .search-input {{
    flex: 1;
    max-width: 350px;
    padding: 7px 14px;
    border: 1px solid var(--border);
    border-radius: 18px;
    background: var(--bg-primary);
    color: var(--text-primary);
    font-size: 13px;
    outline: none;
    transition: border-color 0.2s;
  }}

  .search-input:focus {{
    border-color: var(--accent);
  }}

  .search-input::placeholder {{
    color: var(--text-secondary);
  }}

  .reset-btn {{
    padding: 7px 14px;
    border: 1px solid var(--border);
    border-radius: 18px;
    background: transparent;
    color: var(--text-secondary);
    font-size: 12px;
    cursor: pointer;
    transition: all 0.15s;
  }}

  .reset-btn:hover {{
    border-color: #f44336;
    color: #f44336;
  }}

  .results-info {{
    padding: 8px 16px;
    font-size: 12px;
    color: var(--text-secondary);
    background: var(--bg-primary);
  }}

  .grid-container {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(175px, 1fr));
    gap: 14px;
    padding: 16px;
    max-width: 1600px;
    margin: 0 auto;
  }}

  .spirit-card {{
    display: none;
    cursor: pointer;
    transition: transform 0.2s;
  }}

  .spirit-card.visible {{
    display: block;
  }}

  .spirit-card:hover {{
    transform: translateY(-4px);
  }}

  .card-inner {{
    position: relative;
    background: var(--bg-card);
    border-radius: 20px;
    overflow: hidden;
    text-align: center;
    height: 275px;
    padding-top: 8px;
  }}

  .card-shadow {{
    position: absolute;
    top: 4px; left: 4px; right: -4px; bottom: -4px;
    background: var(--card-color);
    border-radius: 20px;
    z-index: 0;
    opacity: 0.8;
  }}

  .card-number {{
    position: relative;
    z-index: 1;
    font-size: 10px;
    color: #555;
  }}

  .card-name {{
    position: relative;
    z-index: 1;
    font-size: 16px;
    color: #292b2d;
    letter-spacing: 5px;
    padding-left: 5px;
    margin-top: -2px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 4px;
  }}

  .variant-dot {{
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: linear-gradient(135deg, #9c27b0, #e040fb);
    display: inline-block;
    flex-shrink: 0;
  }}

  .card-image {{
    position: relative;
    z-index: 1;
    width: 155px;
    height: 155px;
    margin: 6px auto 0;
  }}

  .card-image img {{
    width: 100%;
    height: 100%;
    object-fit: contain;
  }}

  .card-element {{
    position: relative;
    z-index: 1;
    font-size: 12px;
    color: #666;
    margin-top: 2px;
  }}

  .form-badge {{
    position: absolute;
    top: 8px;
    right: 8px;
    z-index: 2;
    font-size: 10px;
    padding: 2px 8px;
    border-radius: 10px;
    color: #fff;
    font-weight: bold;
  }}

  .form-badge.region {{
    background: linear-gradient(135deg, #ff9800, #f57c00);
  }}

  .form-badge.boss {{
    background: linear-gradient(135deg, #f44336, #c62828);
  }}

  .no-results {{
    text-align: center;
    padding: 60px 20px;
    color: var(--text-secondary);
    font-size: 16px;
    display: none;
  }}

  .modal-overlay {{
    display: none;
    position: fixed;
    top: 0; left: 0; right: 0; bottom: 0;
    background: rgba(0,0,0,0.75);
    z-index: 1000;
    justify-content: center;
    align-items: center;
  }}

  .modal-overlay.active {{
    display: flex;
  }}

  .modal {{
    background: var(--bg-secondary);
    border-radius: 16px;
    padding: 28px;
    max-width: 380px;
    width: 90%;
    text-align: center;
    border: 1px solid var(--border);
    position: relative;
  }}

  .modal-close {{
    position: absolute;
    top: 8px; right: 14px;
    background: none;
    border: none;
    color: var(--text-secondary);
    font-size: 24px;
    cursor: pointer;
  }}

  .modal-close:hover {{
    color: var(--text-primary);
  }}

  .modal-img {{
    width: 180px;
    height: 180px;
    object-fit: contain;
    margin: 0 auto 12px;
    display: block;
  }}

  .modal-name {{
    font-size: 22px;
    color: var(--accent);
    letter-spacing: 4px;
  }}

  .modal-info {{
    margin-top: 12px;
    font-size: 14px;
    color: var(--text-secondary);
    line-height: 2;
  }}

  .modal-info span {{
    color: var(--text-primary);
  }}

  .modal-link {{
    display: inline-block;
    margin-top: 14px;
    padding: 8px 24px;
    background: var(--accent);
    color: #000;
    text-decoration: none;
    border-radius: 20px;
    font-size: 13px;
    font-weight: bold;
    transition: opacity 0.2s;
  }}

  .modal-link:hover {{
    opacity: 0.85;
  }}

  .back-to-top {{
    position: fixed;
    bottom: 20px;
    right: 20px;
    width: 40px;
    height: 40px;
    background: var(--accent);
    color: #000;
    border: none;
    border-radius: 50%;
    font-size: 20px;
    cursor: pointer;
    display: none;
    z-index: 50;
    box-shadow: 0 2px 8px rgba(0,0,0,0.3);
  }}

  @media (max-width: 768px) {{
    .header h1 {{ font-size: 20px; letter-spacing: 4px; }}
    .stats-bar {{ gap: 12px; }}
    .grid-container {{
      grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
      gap: 10px;
      padding: 10px;
    }}
    .card-inner {{ height: 230px; }}
    .card-name {{ font-size: 13px; letter-spacing: 3px; }}
    .card-image {{ width: 120px; height: 120px; }}
    .filter-label {{ min-width: 56px; font-size: 11px; }}
    .filter-btn {{ font-size: 11px; padding: 3px 8px; }}
  }}

  @media (max-width: 480px) {{
    .grid-container {{
      grid-template-columns: repeat(3, 1fr);
      gap: 6px;
      padding: 8px;
    }}
    .card-inner {{ height: 195px; border-radius: 14px; }}
    .card-name {{ font-size: 11px; letter-spacing: 1px; }}
    .card-number {{ font-size: 9px; }}
    .card-image {{ width: 85px; height: 85px; }}
    .form-badge {{ font-size: 9px; padding: 1px 6px; top: 4px; right: 4px; }}
    .variant-dot {{ width: 6px; height: 6px; }}
  }}
</style>
</head>
<body>

<div class="header">
  <h1>精灵图鉴</h1>
  <div class="subtitle">洛克王国：世界</div>
</div>

<div class="stats-bar">
  <div class="stat-item">总数 <span class="stat-value" id="totalCount">{len(spirits)}</span></div>
  <div class="stat-item">最终形态 <span class="stat-value">{sum(1 for s in spirits if s['type']=='最终形态')}</span></div>
  <div class="stat-item">地区形态 <span class="stat-value">{sum(1 for s in spirits if s.get('form')=='地区形态')}</span></div>
  <div class="stat-item">首领形态 <span class="stat-value">{sum(1 for s in spirits if s.get('form')=='首领形态')}</span></div>
  <div class="stat-item">有异色 <span class="stat-value">{sum(1 for s in spirits if s.get('has_variant')=='是')}</span></div>
</div>

<div class="filter-panel">
  <div class="filter-row">
    <div class="filter-label">查看全部</div>
    <div class="filter-buttons" data-group="all">
      <button class="filter-btn active" data-value="all">全部</button>
    </div>
  </div>
  <div class="filter-row">
    <div class="filter-label">精灵类型</div>
    <div class="filter-buttons" data-group="type">
      <button class="filter-btn" data-value="Ⅰ阶">Ⅰ阶</button>
      <button class="filter-btn" data-value="Ⅱ阶">Ⅱ阶</button>
      <button class="filter-btn" data-value="最终形态">最终形态</button>
      <button class="filter-btn" data-value="地区形态">地区形态</button>
      <button class="filter-btn" data-value="首领形态">首领形态</button>
    </div>
  </div>
  <div class="filter-row">
    <div class="filter-label">精灵异色</div>
    <div class="filter-buttons" data-group="variant">
      <button class="filter-btn" data-value="是">有异色</button>
      <button class="filter-btn" data-value="否">没异色</button>
    </div>
  </div>
  <div class="filter-row">
    <div class="filter-label">精灵属性</div>
    <div class="filter-buttons" data-group="element">
      {element_btns}
    </div>
  </div>
</div>

<div class="search-bar">
  <input type="text" class="search-input" id="searchInput" placeholder="搜索精灵名称或编号...">
  <button class="reset-btn" id="resetBtn">重置筛选</button>
</div>

<div class="results-info">
  显示 <span id="visibleCount">0</span> / <span id="totalCount2">{len(spirits)}</span> 个精灵
</div>

<div class="grid-container" id="grid">
  {''.join(cards_html)}
</div>

<div class="no-results" id="noResults">没有找到匹配的精灵</div>

<div class="modal-overlay" id="modal">
  <div class="modal">
    <button class="modal-close" onclick="closeModal()">&times;</button>
    <img class="modal-img" id="modalImg" src="" alt="">
    <div class="modal-name" id="modalName"></div>
    <div class="modal-info" id="modalInfo"></div>
    <a class="modal-link" id="modalLink" href="#" target="_blank">查看WIKI详情</a>
  </div>
</div>

<button class="back-to-top" id="backToTop" onclick="window.scrollTo({{top:0,behavior:'smooth'}})">&#8679;</button>

<script>
const spiritsData = {json.dumps(spirits, ensure_ascii=False)};
const cards = document.querySelectorAll('.spirit-card');
const searchInput = document.getElementById('searchInput');
const visibleCount = document.getElementById('visibleCount');
const noResults = document.getElementById('noResults');
const backToTop = document.getElementById('backToTop');

let activeFilters = {{}};

document.querySelectorAll('.filter-buttons').forEach(group => {{
  const groupName = group.dataset.group;
  group.querySelectorAll('.filter-btn').forEach(btn => {{
    btn.addEventListener('click', () => {{
      if (groupName === 'all') {{
        activeFilters = {{}};
        document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
      }} else {{
        document.querySelector('[data-group="all"] .filter-btn').classList.remove('active');
        if (btn.classList.contains('active')) {{
          btn.classList.remove('active');
          delete activeFilters[groupName];
          if (Object.keys(activeFilters).length === 0) {{
            document.querySelector('[data-group="all"] .filter-btn').classList.add('active');
          }}
        }} else {{
          group.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
          btn.classList.add('active');
          activeFilters[groupName] = btn.dataset.value;
        }}
      }}
      applyFilters();
    }});
  }});
}});

searchInput.addEventListener('input', () => applyFilters());

document.getElementById('resetBtn').addEventListener('click', () => {{
  activeFilters = {{}};
  searchInput.value = '';
  document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
  document.querySelector('[data-group="all"] .filter-btn').classList.add('active');
  applyFilters();
}});

function applyFilters() {{
  const query = searchInput.value.trim().toLowerCase();
  let count = 0;

  cards.forEach((card, i) => {{
    const s = spiritsData[i];
    let show = true;

    if (activeFilters.type) {{
      const tf = activeFilters.type;
      if (tf === '地区形态') {{
        show = show && s.form === '地区形态';
      }} else if (tf === '首领形态') {{
        show = show && s.form === '首领形态';
      }} else {{
        show = show && s.type === tf && s.form === '原始形态';
      }}
    }}

    if (activeFilters.variant) {{
      show = show && s.has_variant === activeFilters.variant;
    }}

    if (activeFilters.element) {{
      show = show && s.element.includes(activeFilters.element);
    }}

    if (query) {{
      const numStr = 'NO.' + String(s.number).padStart(3, '0');
      show = show && (s.name.toLowerCase().includes(query) || numStr.includes(query) || String(s.number).includes(query));
    }}

    card.classList.toggle('visible', show);
    if (show) count++;
  }});

  visibleCount.textContent = count;
  noResults.style.display = count === 0 ? 'block' : 'none';
}}

applyFilters();

cards.forEach((card, i) => {{
  card.addEventListener('click', () => openModal(spiritsData[i]));
}});

function openModal(s) {{
  document.getElementById('modalImg').src = s.local_image || s.image_thumb || '';
  document.getElementById('modalImg').alt = s.name;
  document.getElementById('modalName').textContent = s.name;
  document.getElementById('modalInfo').innerHTML =
    '<div>编号: <span>NO.' + String(s.number).padStart(3,'0') + '</span></div>' +
    '<div>属性: <span>' + s.element + '</span></div>' +
    '<div>类型: <span>' + s.type + '</span></div>' +
    '<div>形态: <span>' + s.form + '</span></div>' +
    '<div>异色: <span>' + (s.has_variant === '是' ? '有' : '无') + '</span></div>';
  document.getElementById('modalLink').href = s.wiki_link || '#';
  document.getElementById('modal').classList.add('active');
}}

function closeModal() {{
  document.getElementById('modal').classList.remove('active');
}}

document.getElementById('modal').addEventListener('click', e => {{
  if (e.target.id === 'modal') closeModal();
}});

document.addEventListener('keydown', e => {{
  if (e.key === 'Escape') closeModal();
}});

window.addEventListener('scroll', () => {{
  backToTop.style.display = window.scrollY > 400 ? 'block' : 'none';
}});
</script>
</body>
</html>'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f'Generated index.html ({len(html)} bytes)')
