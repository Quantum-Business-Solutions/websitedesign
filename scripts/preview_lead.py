"""Lead capture that works: the form that shows where a lead goes, and the planner that routes one.

Two things live here.

1. The form behaviour (LEAD_JS). Every <form data-lead> validates, then shows a confirmation that says which team gets
   the lead and what happens next, with a card of the HubSpot record it would create. In the preview nothing is sent,
   and the page says so. Put data-hs-portal and data-hs-form on the form and the same code posts to HubSpot's Forms API
   instead, which is the whole switch from preview to live.
2. The planner section (type "planner"): three questions, a recommendation, and a hand-off to the contact form with the
   answers filled in. All wording comes from the brand's content file; nothing here is specific to a client.
"""
from __future__ import annotations

import json

LEAD_CSS = r"""
.pv-lead-out{margin-top:6px}.pv-lead-out[hidden]{display:none}
.q-form .pv-err{display:block;font-size:13px;color:#b3261e;margin:6px 0 0}
.q-form [aria-invalid=true]{border-color:#b3261e!important;outline:none;box-shadow:0 0 0 2px rgba(179,38,30,.18)}
.q-form textarea{width:100%;min-height:96px;font:inherit;font-size:16px;padding:12px 14px;border:1px solid var(--border);border-radius:var(--radius);background:var(--bg);color:var(--fg);resize:vertical}
.pv-prefill{font-size:13.5px;color:var(--accent-ink);background:var(--accent-wash,rgba(0,75,141,.08));border-radius:var(--radius);padding:9px 12px;margin:0 0 14px;line-height:1.45}
.pv-done{display:grid;gap:18px}
.pv-done h3{margin:0;font-size:clamp(22px,2.4vw,28px);line-height:1.15}
.pv-done ol{list-style:none;margin:0;padding:0;display:grid;gap:10px;counter-reset:s}
.pv-done ol li{counter-increment:s;display:grid;grid-template-columns:30px 1fr;gap:12px;align-items:start;font-size:15.5px;line-height:1.45}
.pv-done ol li::before{content:counter(s);width:30px;height:30px;border-radius:50%;background:var(--accent);color:var(--cta-fg,#fff);font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:center}
.pv-rec{border:1px dashed var(--border);border-radius:var(--radius);padding:14px 16px;background:var(--bg-alt,var(--bg))}
.pv-rec b.t{display:block;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--fg-muted);margin-bottom:8px}
.pv-rec dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:6px 14px;font-size:14px}.pv-rec dt{color:var(--fg-muted)}.pv-rec dd{margin:0;color:var(--fg);font-weight:600;overflow-wrap:anywhere}
.pv-rec p{margin:10px 0 0;font-size:12.5px;color:var(--fg-muted);line-height:1.45}
.pv-plan{display:grid;gap:26px}
.pv-plan-card{background:var(--card);border:1px solid var(--border);border-radius:var(--radius);padding:clamp(20px,3vw,36px);max-width:980px;margin:0 auto;width:100%}
.pv-plan-dots{display:flex;gap:8px;list-style:none;margin:0 0 22px;padding:0}.pv-plan-dots li{flex:1;height:5px;border-radius:3px;background:var(--border);transition:background .25s}.pv-plan-dots li.on{background:var(--accent)}
.pv-plan h3.q{margin:0 0 6px;font-size:clamp(22px,2.6vw,30px);line-height:1.15}.pv-plan .hint{margin:0 0 20px;color:var(--fg-muted);font-size:15px}
.pv-plan [role=radiogroup]{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.pv-plan .opt{all:unset;box-sizing:border-box;cursor:pointer;display:flex;flex-direction:column;gap:4px;padding:16px 18px;min-height:68px;border:1px solid var(--border);border-radius:var(--radius);background:var(--bg);color:var(--fg);transition:border-color .15s,box-shadow .15s,transform .15s}
.pv-plan .opt b{font-size:16.5px;line-height:1.25}.pv-plan .opt small{font-size:13.5px;color:var(--fg-muted);line-height:1.35}
.pv-plan .opt:hover{border-color:var(--accent);transform:translateY(-1px)}.pv-plan .opt:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.pv-plan .opt[aria-checked=true]{border-color:var(--accent);box-shadow:0 0 0 2px var(--accent) inset}
.pv-plan .back{all:unset;cursor:pointer;margin-top:18px;font-size:14.5px;color:var(--fg-muted);text-decoration:underline;text-underline-offset:3px;min-height:44px;display:inline-flex;align-items:center}
.pv-plan .back:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.pv-plan [hidden]{display:none!important}
.pv-plan .res{display:grid;gap:16px}.pv-plan .res .why{font-size:14px;color:var(--fg-muted)}
.pv-plan .res .eb{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent-ink);font-weight:700}
.pv-plan .res h3{margin:0;font-size:clamp(26px,3.2vw,38px);line-height:1.1}.pv-plan .res p{margin:0;font-size:17px;line-height:1.55;color:var(--fg)}
.pv-plan .res .btns{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:4px}
@media(max-width:700px){.pv-plan [role=radiogroup]{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){.pv-plan .opt{transition:none}.pv-plan .opt:hover{transform:none}}
"""

LEAD_JS = r"""
(function(){
var forms=[].slice.call(document.querySelectorAll('form[data-lead]'));if(!forms.length)return;
var R=window.PV_ROUTE||{},D=R['default']||{team:'IMS team',steps:[]};
var q=new URLSearchParams(location.search);
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function find(f,sel){return f.querySelector(sel)}
function fieldErr(inp,msg){inp.setAttribute('aria-invalid','true');var s=inp.nextElementSibling;if(!(s&&s.classList.contains('pv-err'))){s=el('span','pv-err');s.setAttribute('role','alert');inp.parentNode.insertBefore(s,inp.nextSibling)}s.textContent=msg}
function clearErr(inp){inp.removeAttribute('aria-invalid');var s=inp.nextElementSibling;if(s&&s.classList.contains('pv-err'))s.remove()}
function split(n){n=(n||'').trim();var i=n.indexOf(' ');return i<0?[n,'']:[n.slice(0,i),n.slice(i+1).trim()]}
forms.forEach(function(f){
  var name=find(f,'input[autocomplete=name]'),mail=find(f,'input[type=email]'),phone=find(f,'input[type=tel]'),org=find(f,'input[autocomplete=organization]'),sel=find(f,'select'),ta=find(f,'textarea'),btn=find(f,'[type=submit]');
  /* hand-off from the planner: ?unit=...&details=... */
  var unit=q.get('unit'),det=q.get('details');
  if(sel&&unit){for(var i=0;i<sel.options.length;i++){if(sel.options[i].text===unit||sel.options[i].value===unit){sel.selectedIndex=i}}}
  if(ta&&det){ta.value=det}
  if((unit||det)&&(sel||ta)&&!f.querySelector('.pv-prefill')){var n=el('p','pv-prefill','We filled in what you told us. Change anything you like.');f.insertBefore(n,f.firstChild)}
  [name,mail].forEach(function(i){if(i)i.addEventListener('input',function(){clearErr(i)})});
  var out=el('div','pv-lead-out');out.hidden=true;out.setAttribute('aria-live','polite');f.appendChild(out);
  f.addEventListener('submit',function(e){
    e.preventDefault();var bad=null;
    if(name&&!name.value.trim()){fieldErr(name,'Please add your name.');bad=bad||name}
    if(mail){var v=mail.value.trim();if(!v){fieldErr(mail,'Please add your work email.');bad=bad||mail}else if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)){fieldErr(mail,'That email does not look right.');bad=bad||mail}}
    if(bad){bad.focus();return}
    var unitName=(sel&&sel.value)||f.getAttribute('data-unit')||'',r=R[unitName]||D;
    var nm=split(name?name.value:''),first=nm[0]||'there';
    var live=f.getAttribute('data-hs-portal')&&f.getAttribute('data-hs-form');
    if(btn){btn.disabled=true;btn.value='Sending'}
    function show(real){
      var box=el('div','pv-done'),h=el('h3',null,'Thank you, '+first+'. This goes to the '+r.team+'.');box.appendChild(h);
      var ol=el('ol');(r.steps&&r.steps.length?r.steps:D.steps||[]).forEach(function(s){ol.appendChild(el('li',null,s))});box.appendChild(ol);
      if(!real){
        var c=el('div','pv-rec');c.appendChild(el('b','t','How this lands in HubSpot'));var dl=el('dl');
        function row(k,v){dl.appendChild(el('dt',null,k));dl.appendChild(el('dd',null,v))}
        row('Contact',(name?name.value.trim():'')+(mail?'  ·  '+mail.value.trim():''));
        if(org&&org.value.trim())row('Company',org.value.trim());
        if(phone&&phone.value.trim())row('Phone',phone.value.trim());
        row('Lifecycle stage','Lead');row('Lead source','Website form, '+((location.pathname.split('/').pop()||'index').replace('.html','').replace(/^index$/,'home').replace(/-/g,' '))+' page');
        if(unitName)row('Business unit',unitName);
        row('Assigned to',r.team);row('Task created','Call back, due '+(r.due||'next business day'));
        if(ta&&ta.value.trim())row('What they told us',ta.value.trim().slice(0,160));
        c.appendChild(dl);c.appendChild(el('p',null,'Preview only. Nothing was sent. On the live site this form posts to your HubSpot form and creates this record, with the same routing.'));box.appendChild(c)
      }
      f.querySelectorAll('label,input,select,textarea,.pv-prefill,.pv-form-note').forEach(function(x){x.style.display='none'});
      out.hidden=false;out.textContent='';out.appendChild(box);box.setAttribute('tabindex','-1');box.focus({preventScroll:false})
    }
    if(live){
      var fl=[{name:'firstname',value:nm[0]},{name:'lastname',value:nm[1]},{name:'email',value:mail.value.trim()}];
      if(phone&&phone.value.trim())fl.push({name:'phone',value:phone.value.trim()});if(org&&org.value.trim())fl.push({name:'company',value:org.value.trim()});
      var msg=((unitName?'Interested in: '+unitName+'. ':'')+(ta?ta.value.trim():'')).trim();if(msg)fl.push({name:'message',value:msg});
      fetch('https://api.hsforms.com/submissions/v3/integration/submit/'+f.getAttribute('data-hs-portal')+'/'+f.getAttribute('data-hs-form'),{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:fl,context:{pageUri:location.href,pageName:document.title}})})
        .then(function(x){if(!x.ok)throw 0;show(true)}).catch(function(){if(btn){btn.disabled=false;btn.value='Try again'}fieldErr(mail||name,'That did not send. Please call or try again.')})
    }else{show(false)}
  })
});
})();
"""

PLANNER_JS = r"""
(function(){
document.querySelectorAll('[data-planner]').forEach(function(root){
  var cfg=JSON.parse(root.querySelector('script[type="application/json"]').textContent);
  var steps=[].slice.call(root.querySelectorAll('.pv-plan-step')),dots=[].slice.call(root.querySelectorAll('.pv-plan-dots li')),res=root.querySelector('.res'),card=root.querySelector('.pv-plan-card');
  var ans=[],i=0;
  function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
  function link(href,label,cls){var a=el('a',cls,label);a.href=href;return a}
  function go(n){i=n;steps.forEach(function(s,k){s.hidden=k!==n});res.hidden=true;dots.forEach(function(d,k){d.classList.toggle('on',k<=n)});var h=steps[n]&&steps[n].querySelector('h3');if(h&&n>0){h.setAttribute('tabindex','-1');h.focus({preventScroll:true})}}
  function done(){
    steps.forEach(function(s){s.hidden=true});dots.forEach(function(d){d.classList.add('on')});res.hidden=false;res.textContent='';
    var o=cfg.outcomes[ans[0].v]||cfg.fallback,size=ans[1]?ans[1].v:'',when=ans[2]?ans[2].v:'';
    res.appendChild(el('div','eb','Our suggestion'));res.appendChild(el('h3',null,o.title));res.appendChild(el('p',null,o.body));
    if(o.sizes&&o.sizes[size])res.appendChild(el('p',null,o.sizes[size]));
    if(cfg.when&&cfg.when[when])res.appendChild(el('p','why',cfg.when[when]));
    res.appendChild(el('div','why','You told us: '+ans.map(function(a){return a.l}).join('  ·  ')));
    var b=el('div','btns');
    var det='Planning: '+ans.map(function(a){return a.l}).join('. ')+'.';
    var contact=cfg.contact+(cfg.contact.indexOf('?')<0?'?':'&')+'unit='+encodeURIComponent(o.unit)+'&details='+encodeURIComponent(det)+'#'+(cfg.anchor||'form');
    b.appendChild(link(contact,cfg.cta,'q-btn'));
    if(o.href)b.appendChild(link(o.href,o.link_label||('See '+o.title),'q-btn-ghost'));
    var cs=o.cases&&o.cases[size];if(cs)b.appendChild(link(cs[1],cs[0],'q-btn-ghost'));
    res.appendChild(b);
    var back=el('button','back','Start over');back.type='button';back.addEventListener('click',function(){ans=[];steps.forEach(function(s){s.querySelectorAll('.opt').forEach(function(x){x.setAttribute('aria-checked','false')})});go(0)});res.appendChild(back);
    res.setAttribute('tabindex','-1');res.focus({preventScroll:true})
  }
  steps.forEach(function(s,k){
    s.querySelectorAll('.opt').forEach(function(o){
      o.addEventListener('click',function(){
        s.querySelectorAll('.opt').forEach(function(x){x.setAttribute('aria-checked',x===o?'true':'false')});
        ans[k]={v:o.getAttribute('data-v'),l:o.getAttribute('data-l')};ans.length=k+1;
        if(k===0&&o.getAttribute('data-v')==='unsure'){done();return}
        if(k+1<steps.length)go(k+1);else done()
      });
      o.addEventListener('keydown',function(e){var g=[].slice.call(s.querySelectorAll('.opt')),j=g.indexOf(o),n=e.key==='ArrowRight'||e.key==='ArrowDown'?1:e.key==='ArrowLeft'||e.key==='ArrowUp'?-1:0;if(n){e.preventDefault();g[(j+n+g.length)%g.length].focus()}})
    });
    var bk=s.querySelector('.back');if(bk)bk.addEventListener('click',function(){go(k-1)})
  });
  go(0)
});
})();
"""


def _planner(s, ctx):
    E = ctx["E"]
    pid = s.get("id", "planner")
    L = ctx["L"]
    steps = s["steps"]
    cfg = {
        "contact": L(s.get("contact_href", "contact.html")),
        "anchor": s.get("contact_anchor", "form"),
        "cta": s.get("cta_label", "Tell us about it"),
        "when": s.get("when", {}),
        "fallback": {"title": "Talk to us", "body": "One form reaches every business unit, and the right person calls you back.", "unit": "Something else", "href": ""},
        "outcomes": {},
    }
    for k, o in s["outcomes"].items():
        oo = dict(o)
        if oo.get("href"):
            oo["href"] = L(oo["href"])
        if oo.get("cases"):
            oo["cases"] = {sz: [c[0], L(c[1])] for sz, c in oo["cases"].items()}
        cfg["outcomes"][k] = oo
    panels = []
    for n, st in enumerate(steps):
        opts = "".join(
            f'<button type="button" role="radio" aria-checked="false" class="opt" data-v="{E(v)}" data-l="{E(lbl)}"><b>{E(lbl)}</b>{f"<small>{E(sub)}</small>" if sub else ""}</button>'
            for lbl, v, sub in st["options"])
        back = '<button type="button" class="back">Back</button>' if n else ""
        hint = '<p class="hint">' + E(st["hint"]) + "</p>" if st.get("hint") else ""
        panels.append(
            f'<div class="pv-plan-step"{"" if n == 0 else " hidden"}><h3 class="q" id="{E(pid)}-q{n}">{E(st["q"])}</h3>'
            f'{hint}'
            f'<div role="radiogroup" aria-labelledby="{E(pid)}-q{n}">{opts}</div>{back}</div>')
    dots = "".join('<li class="on"></li>' if n == 0 else "<li></li>" for n in range(len(steps)))
    cfg_json = json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/")
    return (f'{ctx["sec_open"](s)} <div class="q-container pv-plan" id="{E(pid)}" data-planner>'
            f'<div class="pv-center"><div class="q-eyebrow">{E(s.get("eyebrow"))}</div><h2 class="q-h2" style="margin-top:22px;max-width:760px">{E(s["heading"])}</h2>'
            f'<p class="q-lead" style="max-width:620px;margin-top:14px">{E(s.get("intro"))}</p></div>'
            f'<div class="pv-plan-card"><ol class="pv-plan-dots" aria-hidden="true">{dots}</ol>{"".join(panels)}<div class="res" hidden></div></div>'
            f'<script type="application/json">{cfg_json}</script></div></section>')


RENDER_LEAD = {"planner": _planner}


def routing_script(content) -> str:
    r = content.get("routing")
    if not r:
        return ""
    return "<script>window.PV_ROUTE=" + json.dumps(r, ensure_ascii=False).replace("</", "<\\/") + ";</script>"
