import zipfile
import re
import os
import glob
import sys
import json

if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

IGNORED_ROUTES = {
    'explore', 'direct', 'reels', 'stories', 'accounts', 'legal',
    'about', '_u', 'p', 'tv', 'reel', 'privacy', 'terms', 'help', 'challenge'
}

def extract_username(raw):
    if not raw or not isinstance(raw, str):
        return None
    u = raw.strip().lstrip('@').lower()
    if 'instagram.com/' in u:
        m = re.search(r'(?:^|//)(?:www\.|m\.)?instagram\.com/(?:_u/)?([a-z0-9._]+)', u, re.I)
        if m:
            u = m.group(1).lower()
    u = u.rstrip('/')
    if not u or u in IGNORED_ROUTES:
        return None
    if not re.match(r'^[a-z0-9._]{1,40}$', u):
        return None
    return u

def parse_html_content(content):
    """HTML içeriğindeki instagram kullanıcı adlarını çeker"""
    usernames = set()
    # 1) <a href="https://www.instagram.com/(_u/)?username">
    links = re.findall(r'href=[\'"]https?://(?:www\.|m\.)?instagram\.com/(?:_u/)?([a-zA-Z0-9._]+)/?(?:\?[^\'"]*)?[\'"]', content, re.I)
    for raw in links:
        u = extract_username(raw)
        if u:
            usernames.add(u)

    # 2) Tablo formatı: <td>Kullanıcı adı / Username</td><td>username</td>
    table_matches = re.findall(r'<td[^>]*>\s*(?:Kullanıcı adı|Kullanici adi|Username)\s*</td>\s*<td[^>]*>\s*([^<\s]+)\s*</td>', content, re.I)
    for raw in table_matches:
        u = extract_username(raw)
        if u:
            usernames.add(u)

    # 3) <h2> yedek
    if not usernames:
        for raw in re.findall(r'<h2[^>]*>([^<]+)</h2>', content, re.I):
            u = extract_username(raw)
            if u:
                usernames.add(u)

    return usernames

def parse_json_content(content):
    """JSON içeriğindeki kullanıcı adlarını çeker"""
    usernames = set()
    try:
        data = json.loads(content)
        items = []
        if isinstance(data, list):
            items = data
        elif isinstance(data, dict):
            for k, v in data.items():
                if isinstance(v, list):
                    items.extend(v)

        for item in items:
            if not isinstance(item, dict):
                continue
            added = False
            if isinstance(item.get('string_list_data'), list):
                for entry in item['string_list_data']:
                    if not isinstance(entry, dict):
                        continue
                    cand = entry.get('value') or entry.get('href')
                    u = extract_username(cand)
                    if u:
                        usernames.add(u)
                        added = True
            if not added and item.get('title'):
                u = extract_username(item['title'])
                if u:
                    usernames.add(u)
                    added = True
            if not added and item.get('value'):
                u = extract_username(item['value'])
                if u:
                    usernames.add(u)
    except Exception:
        pass
    return usernames

def extract_from_zip(zip_path):
    followers = set()
    following = set()
    with zipfile.ZipFile(zip_path, 'r') as z:
        for f in z.namelist():
            base = os.path.basename(f).lower()
            if re.match(r'^followers(_\d+)?\.(html|json)$', base):
                raw = z.read(f).decode('utf-8', errors='ignore')
                if base.endswith('.html'):
                    followers.update(parse_html_content(raw))
                else:
                    followers.update(parse_json_content(raw))
            elif re.match(r'^following(_\d+)?\.(html|json)$', base):
                raw = z.read(f).decode('utf-8', errors='ignore')
                if base.endswith('.html'):
                    following.update(parse_html_content(raw))
                else:
                    following.update(parse_json_content(raw))
    return followers, following

def generate_interactive_report(followers, following):
    not_following_back = sorted(list(following - followers))
    fans = sorted(list(followers - following))
    mutual = sorted(list(following & followers))

    html = f"""<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Instagram Takipçi Analiz Raporu</title>
  <style>
    :root {{
      --bg: #0f1117;
      --card-bg: #1a1d26;
      --card-border: #2b3040;
      --text: #e6edf3;
      --text-muted: #8b949e;
      --primary: #e1306c;
      --accent: linear-gradient(45deg, #f09433, #e6683c, #dc2743, #cc2366, #bc1888);
      --danger: #f85149;
      --success: #3fb950;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
    body {{ background: var(--bg); color: var(--text); padding: 24px 16px; min-height: 100vh; }}
    .container {{ max-width: 850px; margin: 0 auto; }}
    header {{ text-align: center; margin-bottom: 24px; }}
    .badge {{ display: inline-block; padding: 6px 14px; border-radius: 20px; background: var(--accent); color: #fff; font-size: 13px; font-weight: bold; margin-bottom: 10px; }}
    h1 {{ font-size: 26px; margin-bottom: 6px; }}
    p.sub {{ color: var(--text-muted); font-size: 14px; }}
    
    .stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(130px, 1fr)); gap: 12px; margin-bottom: 20px; }}
    .stat-card {{ background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 10px; padding: 14px; text-align: center; }}
    .stat-num {{ font-size: 26px; font-weight: bold; }}
    .stat-num.danger {{ color: var(--danger); }}
    .stat-lbl {{ font-size: 12px; color: var(--text-muted); margin-top: 4px; }}

    .search-box {{ margin-bottom: 16px; }}
    .search-box input {{ width: 100%; padding: 12px 16px; background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 10px; color: var(--text); font-size: 14px; outline: none; }}
    .search-box input:focus {{ border-color: var(--primary); }}

    .tabs {{ display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 16px; }}
    .tab-btn {{ background: #21262d; border: 1px solid var(--card-border); color: var(--text-muted); padding: 8px 16px; border-radius: 8px; font-size: 13px; font-weight: 600; cursor: pointer; transition: 0.15s; }}
    .tab-btn:hover {{ background: #2b3040; color: #fff; }}
    .tab-btn.active {{ background: var(--accent); color: #fff; border-color: transparent; }}

    .results {{ background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 12px; overflow: hidden; }}
    .results-head {{ padding: 14px 18px; background: #141720; border-bottom: 1px solid var(--card-border); display: flex; justify-content: space-between; align-items: center; font-size: 13px; color: var(--text-muted); }}
    .copy-btn {{ background: #2b3040; color: var(--text); border: none; padding: 6px 12px; border-radius: 6px; font-size: 12px; cursor: pointer; }}
    .copy-btn:hover {{ background: #383f54; }}
    
    ul.user-list {{ list-style: none; max-height: 550px; overflow-y: auto; }}
    li.user-item {{ display: flex; justify-content: space-between; align-items: center; padding: 12px 18px; border-bottom: 1px solid #232736; }}
    li.user-item:hover {{ background: #212533; }}
    .user-info {{ display: flex; align-items: center; gap: 12px; }}
    .user-idx {{ font-size: 12px; color: var(--text-muted); min-width: 32px; }}
    .avatar {{ width: 34px; height: 34px; border-radius: 50%; background: #2b3040; color: #ff8ca3; display: flex; align-items: center; justify-content: center; font-weight: bold; font-size: 13px; }}
    .username {{ font-weight: 600; font-size: 14px; }}
    .btn-profile {{ color: #58a6ff; text-decoration: none; font-size: 12px; padding: 6px 12px; border-radius: 6px; background: rgba(88,166,255,0.1); border: 1px solid rgba(88,166,255,0.2); transition: 0.15s; }}
    .btn-profile:hover {{ background: rgba(88,166,255,0.25); }}
  </style>
</head>
<body>
  <div class="container">
    <header>
      <div class="badge">ANALIZ TAMAMLANDI</div>
      <h1>Instagram Takipçi Raporu</h1>
      <p class="sub">Hesabınızın güncel verilerine göre oluşturulmuş interaktif rapor.</p>
    </header>

    <div class="stats">
      <div class="stat-card">
        <div class="stat-num">{len(following)}</div>
        <div class="stat-lbl">Takip Ettiklerin</div>
      </div>
      <div class="stat-card">
        <div class="stat-num">{len(followers)}</div>
        <div class="stat-lbl">Seni Takip Edenler</div>
      </div>
      <div class="stat-card">
        <div class="stat-num danger">{len(not_following_back)}</div>
        <div class="stat-lbl">Geri Takip Etmeyenler</div>
      </div>
      <div class="stat-card">
        <div class="stat-num">{len(fans)}</div>
        <div class="stat-lbl">Senin Takip Etmediklerin</div>
      </div>
      <div class="stat-card">
        <div class="stat-num">{len(mutual)}</div>
        <div class="stat-lbl">Ortak Takip</div>
      </div>
    </div>

    <div class="tabs">
      <button class="tab-btn active" data-type="not_following_back">Geri Takip Etmeyenler ({len(not_following_back)})</button>
      <button class="tab-btn" data-type="fans">Senin Takip Etmediklerin ({len(fans)})</button>
      <button class="tab-btn" data-type="mutual">Karşılıklı Takip ({len(mutual)})</button>
      <button class="tab-btn" data-type="all_following">Tüm Takip Ettiklerin ({len(following)})</button>
    </div>

    <div class="search-box">
      <input type="text" id="searchInput" placeholder="Kullanıcı adı ara...">
    </div>

    <div class="results">
      <div class="results-head">
        <span id="resultsTitle">Geri Takip Etmeyenler</span>
        <button class="copy-btn" id="copyBtn">Listeyi Kopyala</button>
      </div>
      <ul class="user-list" id="userList"></ul>
    </div>
  </div>

  <script>
    const data = {{
      not_following_back: {json.dumps(not_following_back)},
      fans: {json.dumps(fans)},
      mutual: {json.dumps(mutual)},
      all_following: {json.dumps(sorted(list(following)))},
      all_followers: {json.dumps(sorted(list(followers)))}
    }};

    let currentTab = 'not_following_back';
    let query = '';

    function render() {{
      let list = data[currentTab] || [];
      if (query.trim()) {{
        list = list.filter(u => u.toLowerCase().includes(query.toLowerCase()));
      }}

      const ul = document.getElementById('userList');
      ul.innerHTML = '';
      if (list.length === 0) {{
        ul.innerHTML = '<li style="padding: 30px; text-align: center; color: var(--text-muted);">Kullanıcı bulunamadı.</li>';
        return;
      }}

      list.forEach((u, i) => {{
        const li = document.createElement('li');
        li.className = 'user-item';
        li.innerHTML = `
          <div class="user-info">
            <span class="user-idx">#${{i + 1}}</span>
            <div class="avatar">${{u.charAt(0).toUpperCase()}}</div>
            <div class="username">${{u}}</div>
          </div>
          <a class="btn-profile" href="https://www.instagram.com/${{u}}/" target="_blank">Profile Git ↗</a>
        `;
        ul.appendChild(li);
      }});
    }}

    document.querySelectorAll('.tab-btn').forEach(btn => {{
      btn.addEventListener('click', () => {{
        document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentTab = btn.getAttribute('data-type');
        document.getElementById('resultsTitle').textContent = btn.textContent;
        render();
      }});
    }});

    document.getElementById('searchInput').addEventListener('input', (e) => {{
      query = e.target.value;
      render();
    }});

    document.getElementById('copyBtn').addEventListener('click', () => {{
      let list = data[currentTab] || [];
      if (query.trim()) {{
        list = list.filter(u => u.toLowerCase().includes(query.toLowerCase()));
      }}
      navigator.clipboard.writeText(list.join('\\n')).then(() => {{
        alert(`${{list.length}} kişi panoya kopyalandı!`);
      }});
    }});

    render();
  </script>
</body>
</html>
"""
    with open("sonuc_raporu.html", "w", encoding="utf-8") as f:
        f.write(html)

def main():
    print("=" * 55)
    print("      INSTAGRAM TAKİPÇİ ANALİZ ARACI")
    print("=" * 55)

    zip_files = glob.glob("*.zip")
    followers = set()
    following = set()

    if zip_files:
        print(f"[+] ZIP dosyası bulundu: {zip_files[0]}")
        followers, following = extract_from_zip(zip_files[0])
    else:
        for f in glob.glob("followers*.*"):
            if f.endswith('.html'):
                with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
                    followers.update(parse_html_content(fp.read()))
            elif f.endswith('.json'):
                with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
                    followers.update(parse_json_content(fp.read()))

        for f in glob.glob("following*.*"):
            if 'recently' in f.lower():
                continue
            if f.endswith('.html'):
                with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
                    following.update(parse_html_content(fp.read()))
            elif f.endswith('.json'):
                with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
                    following.update(parse_json_content(fp.read()))

    if not followers and not following:
        print("\n[!] Klasörde takipçi verisi bulunamadı!")
        return

    not_following_back = sorted(list(following - followers))
    fans = sorted(list(followers - following))
    mutual = sorted(list(following & followers))

    print("\n" + "-" * 55)
    print("📊 İSTATİSTİKLER:")
    print(f" • Takip Ettiklerin        : {len(following)}")
    print(f" • Seni Takip Edenler       : {len(followers)}")
    print(f" • Karşılıklı Takipleşilen  : {len(mutual)}")
    print(f" • SENİ GERİ TAKİP ETMEYEN : {len(not_following_back)}")
    print(f" • Senin Takip Etmediklerin : {len(fans)}")
    print("-" * 55)

    with open("geri_takip_etmeyenler.txt", "w", encoding="utf-8") as out:
        out.write(f"--- SENİ GERİ TAKİP ETMEYENLER ({len(not_following_back)} Kişi) ---\n\n")
        for u in not_following_back:
            out.write(f"https://www.instagram.com/{u}/\n")

    generate_interactive_report(followers, following)

    print(f"\n[✓] Seni geri takip etmeyen {len(not_following_back)} kişi 'geri_takip_etmeyenler.txt' dosyasına kaydedildi!")
    print(f"[✓] İnteraktif görsel rapor 'sonuc_raporu.html' olarak oluşturuldu!")

if __name__ == '__main__':
    main()
