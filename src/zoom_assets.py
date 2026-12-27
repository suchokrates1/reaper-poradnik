import re, base64, os
import zoom_meta

FIGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figs")
ZOOMCTX_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "zoomctx")
OUT_IMG_DIR = os.environ.get("REAPER_IMG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "deploy", "site", "images")
_emitted = set()
def _emit(src_path, out_name):
    import shutil
    os.makedirs(OUT_IMG_DIR, exist_ok=True)
    if out_name not in _emitted:
        shutil.copyfile(src_path, os.path.join(OUT_IMG_DIR, out_name))
        _emitted.add(out_name)
    return "images/" + out_name

CSS_SNIPPET = """
.zoomfig { margin:1.1rem 0 1.6rem; }
.zoomstage { position:relative; overflow:hidden; border:3px solid var(--imgborder); border-radius:0.4rem; box-shadow:0 2px 10px rgba(0,0,0,0.18); background:#000; }
.zoomstage img { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; display:block; border:0; border-radius:0; box-shadow:none; }
.zoomstage .zoom-wide { opacity:0; z-index:2; }
.zoomstage .zoom-detail { opacity:1; z-index:1; }
@keyframes rvm-zoom-wide {
  0%, 10% { opacity:1; transform:scale(1); }
  45% { opacity:0; transform:scale(var(--zoom-scale,1)); }
  80% { opacity:0; transform:scale(var(--zoom-scale,1)); }
  90%, 100% { opacity:1; transform:scale(1); }
}
@keyframes rvm-zoom-detail {
  0%, 10% { opacity:0; }
  45% { opacity:1; }
  80% { opacity:1; }
  90%, 100% { opacity:0; }
}
.zoomstage.playing .zoom-wide { animation: rvm-zoom-wide 6s ease-in-out infinite; }
.zoomstage.playing .zoom-detail { animation: rvm-zoom-detail 6s ease-in-out infinite; }
.zoom-replay { display:inline-flex; align-items:center; gap:0.4rem; margin-top:0.6rem; font:inherit; font-size:0.95rem; padding:0.45rem 0.85rem; border:2px solid var(--accent); border-radius:0.4rem; background:var(--bg); color:var(--fg); cursor:pointer; }
.zoom-replay:hover, .zoom-replay:focus-visible { background:var(--accent); color:var(--btnfg); }
@media (prefers-reduced-motion: reduce) { .zoom-wide, .zoom-replay { display:none !important; } }
"""

JS_SNIPPET = """
(function(){
  function playZoom(stage){
    if (!stage) return;
    stage.classList.remove('playing');
    void stage.offsetWidth;
    stage.classList.add('playing');
  }
  function initZoomFigs(root){
    var scope = root || document;
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var stages = scope.querySelectorAll('.zoomstage');
    if (stages.length && !reduce && 'IntersectionObserver' in window) {
      var io = new IntersectionObserver(function(entries){
        entries.forEach(function(entry){
          if (entry.isIntersecting) { entry.target.classList.add('playing'); }
          else { entry.target.classList.remove('playing'); }
        });
      }, {threshold:0.4});
      stages.forEach(function(s){ io.observe(s); });
    }
    scope.querySelectorAll('.zoom-replay').forEach(function(btn){
      if (btn.dataset.rvmWired) return;
      btn.dataset.rvmWired = '1';
      btn.addEventListener('click', function(){
        var fig = btn.closest('.zoomfig');
        var stage = fig ? fig.querySelector('.zoomstage') : null;
        playZoom(stage);
      });
    });
  }
  window.rvmInitZoomFigs = initZoomFigs;
  document.addEventListener('DOMContentLoaded', function(){ initZoomFigs(document); });
})();
"""

_IMG_TAG_RE = re.compile(r'<img\s+([^>]*?)/?>')
_b64_cache = {}

def _b64(path):
    if path not in _b64_cache:
        with open(path, "rb") as f:
            _b64_cache[path] = base64.b64encode(f.read()).decode("ascii")
    return _b64_cache[path]

def _build_zoomfig(name, alt):
    meta = zoom_meta.ZOOM.get(name)
    detail_path = os.path.join(FIGS_DIR, f"{name}.jpg")
    if meta is None or not os.path.exists(detail_path):
        # fallback: plain image if something is missing
        detail_src = _emit(detail_path, f"{name}.jpg") if os.path.exists(detail_path) else ""
        return f'<img class="fig" loading="lazy" src="{detail_src}" alt="{alt}">'
    ctx_path = os.path.join(ZOOMCTX_DIR, f"{name}.jpg")
    detail_src = _emit(detail_path, f"{name}.jpg")
    ctx_src = _emit(ctx_path, f"{name}.ctx.jpg")
    cw, ch = meta["cw"], meta["ch"]
    scale, ox, oy = meta["scale"], meta["ox"], meta["oy"]
    return (
        f'<figure class="zoomfig">'
        f'<div class="zoomstage" style="aspect-ratio:{cw}/{ch};">'
        f'<img class="zoom-wide" aria-hidden="true" alt="" loading="lazy" '
        f'style="transform-origin:{ox}% {oy}%; --zoom-scale:{scale};" '
        f'src="{ctx_src}">'
        f'<img class="zoom-detail" loading="lazy" alt="{alt}" '
        f'src="{detail_src}">'
        f'</div>'
        f'<button type="button" class="zoom-replay">↻ Pokaż na całym oknie REAPERA</button>'
        f'</figure>'
    )

def replace_fig_imgs(html_str):
    def repl(m):
        attrs = m.group(1)
        srcm = re.search(r'src="figs/([a-zA-Z0-9_-]+)\.jpg"', attrs)
        if not srcm:
            return m.group(0)
        name = srcm.group(1)
        altm = re.search(r'alt="([^"]*)"', attrs)
        alt = altm.group(1) if altm else ""
        return _build_zoomfig(name, alt)
    return _IMG_TAG_RE.sub(repl, html_str)
