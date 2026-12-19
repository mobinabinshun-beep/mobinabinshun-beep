#!/usr/bin/env python3
"""Build one same-origin Product QA artifact with a fail-closed Emergency slot."""
import argparse, hashlib, html, json, re, shutil, sys
from pathlib import Path, PurePosixPath


def fail(message): raise ValueError(message)
def require(condition, message):
    if not condition: fail(message)
def read_json(path):
    try: return json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception as exc: fail(f"Cannot read JSON {path}: {type(exc).__name__}")
def git_blob_sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
def sha256(data): return hashlib.sha256(data).hexdigest()


def safe_source_file(root, relative):
    rel=str(relative); p=PurePosixPath(rel)
    require(rel and not p.is_absolute() and ".." not in p.parts and "\\" not in rel, f"Unsafe candidate path: {rel!r}")
    root=Path(root).resolve(); target=root.joinpath(*p.parts)
    try: target.resolve(strict=True).relative_to(root)
    except Exception: fail(f"Candidate path escapes root or is missing: {rel}")
    cursor=root
    for part in p.parts:
        cursor=cursor/part
        require(not cursor.is_symlink(), f"Symlink not allowed: {rel}")
    require(target.is_file(), f"Not a regular file: {rel}")
    return target


def check_activation(product, evidence):
    main=product.get("main") or {}; e=product.get("emergency") or {}
    gate=product.get("gatePack") or {}; nav=product.get("publicNavigation") or {}
    require(gate.get("status")=="ACTIVE" and gate.get("homeOnly") is True and gate.get("mainDefault") is True,
            "Product Gate Pack must be explicitly ACTIVE, Home-only, with Main as default")
    require(gate.get("singleDeployment") is True and gate.get("noIframe") is True and gate.get("oneRuntimeAtATime") is True,
            "Single-deployment/no-iframe/one-runtime policy required")
    require(nav.get("packGateVisibility")=="ACTIVE_HOME_ONLY" and nav.get("emergencyRoute")=="GATE_PACK_ONLY",
            "Public navigation must be Gate-Pack-only")
    require(e.get("candidateStatus")=="ACTIVE", "Emergency candidate is not ACTIVE")
    require(re.fullmatch(r"[0-9a-f]{40}",str(main.get("packCommit",""))), "Main SHA invalid")
    require(re.fullmatch(r"[0-9a-f]{40}",str(e.get("packCommit",""))), "Emergency SHA invalid")
    require(e.get("candidateId") and e.get("candidateVersion") and e.get("reportUrl"), "Candidate identity/report path missing")
    require(e.get("machineQaStatus")=="PASS" and e.get("integrityStatus")=="PASS" and e.get("noDeployGuardStatus")=="PASS",
            "Machine QA, Integrity and No-Deploy must all PASS")
    require(re.fullmatch(r"[0-9a-f]{40}",str(main.get("sourceCommit",""))), "Main source provenance SHA invalid")
    require(evidence.get("candidateCommit")==e.get("packCommit"), "Evidence is not bound to exact candidate SHA")
    for name,key in (("machineQa","machineQaRunId"),("integrity","integrityRunId"),("noDeployGuard","noDeployGuardRunId")):
        result=evidence.get(name) or {}
        require(result.get("status")=="success" and result.get("headSha")==e.get("packCommit"), f"{name} evidence not successful on exact SHA")
        require(int(result.get("runId",0))>0 and int(result["runId"])==int(e.get(key,0)), f"{name} run ID mismatch")
        require(result.get("url"), f"{name} run URL missing")
    return main,e,gate


def validate_candidate(root, product_e):
    root=Path(root).resolve(); mb=(root/"emergency-pack-manifest.json").read_bytes()
    m=json.loads(mb.decode("utf-8")); lifecycle=m.get("candidateLifecycle") or {}; deploy=m.get("deployment") or {}
    gate=deploy.get("productCanonicalGatePack") or {}
    require(m.get("status")=="MANUAL-DEMO-CANDIDATE","Emergency source is not a Line-2 candidate")
    require(m.get("candidateIdentityId")==product_e.get("candidateId"),"Candidate ID mismatch")
    require(m.get("candidateVersion")==product_e.get("candidateVersion") or m.get("packVersion")==product_e.get("candidateVersion"),"Candidate version mismatch")
    require(m.get("runtimeRefreshSourceCommit")==product_e.get("sourceRuntimeCommit"),"Runtime source SHA mismatch")
    require(m.get("publicGatePackAllowed") is True and m.get("publicTesterRouteAllowed") is True and m.get("localOnlyGatePackAllowed") is False,"Product Gate Pack policy mismatch")
    require(lifecycle.get("publicGatePackAllowed") is True and lifecycle.get("localOnlyGatePackAllowed") is False and lifecycle.get("promotionEligible") is False,"Candidate lifecycle unsafe")
    require(deploy.get("publicGatePackAllowed") is True and deploy.get("publicTesterRouteAllowed") is True and deploy.get("localOnlyGatePackAllowed") is False,"Nested deployment Gate Pack policy mismatch")
    require(deploy.get("publicDeploymentAllowed") is False and gate.get("allowed") is True and gate.get("route")=="SAME_ORIGIN_PRODUCT_CANONICAL_HOME_ONLY"
            and gate.get("standaloneEmergencyPagesAllowed") is False and gate.get("directEmergencyUrlAllowed") is False,"Standalone Emergency Pages/direct URL must remain blocked")
    require(deploy.get("pages")!="CANONICAL-SAME-ORIGIN-ONLY","Emergency must not become an independent Pages deployment")
    bi=read_json(root/"build-info.json")
    require(bi.get("identityId")==m.get("candidateIdentityId"),"Emergency build-info identity mismatch")
    require(bi.get("machineQaStatus")=="PENDING" and bi.get("humanQa")=="PENDING" and bi.get("ownerProductApproval")=="PENDING",
            "Emergency candidate must remain unaccepted and unpromoted")
    dm=m.get("dataModel") or {}
    require(dm.get("playerDataCopied") is False and dm.get("crossDeviceSync") is False,"Player data copy/sync is prohibited")
    main_ns={str(v) for k,v in dm.items() if k.startswith("main") and "Namespace" in k and v}
    emergency_ns={str(v) for k,v in dm.items() if k.startswith("emergency") and "Namespace" in k and v}
    for key,value in dm.items():
        if isinstance(value,str) and key.endswith(("Key","Prefix")) and value.startswith(("nu-emergency-","nu_emergency_","nu.emergency.")):
            emergency_ns.add(value)
    require(emergency_ns and not (main_ns & emergency_ns),"Emergency storage/cache namespaces missing or colliding")
    require(all(x.startswith(("nu-emergency-","nu_emergency_","nu.emergency.")) for x in emergency_ns),"Emergency namespace not isolated")
    require(dm.get("browserLocalOnly") is True and dm.get("serverAuthoritativeWallet") is False,
            "Emergency player data must remain browser-local and non-authoritative")
    wf=root/".github"/"workflows"; require(wf.is_dir(),"Emergency workflow inventory missing")
    files=list(wf.glob("*.yml"))+list(wf.glob("*.yaml")); require(files,"Emergency no-deploy workflow missing")
    wftext="\n".join(x.read_text(encoding="utf-8") for x in files)
    require(not re.search(r"(?m)^\s*pages\s*:\s*write\s*$",wftext) and not re.search(r"uses:\s*actions/deploy-pages@",wftext),
            "Emergency repo contains a Pages deployment capability")
    guard=root/".github"/"workflows"/"deploy-emergency-pages.yml"
    require(guard.is_file() and "disabled" in guard.read_text(encoding="utf-8").lower(),"Emergency no-deploy guard missing")
    entries=m.get("files") or []; require(entries and m.get("sourceFileCount")==len(entries),"Candidate inventory count mismatch")
    optional={str(x.get("path")) for x in m.get("missingOptionalAssets",[]) if isinstance(x,dict)}
    seen=set(); verified=[]; skipped=[]
    for item in entries:
        rel=str(item.get("path","")); require(rel not in seen,f"Duplicate candidate path: {rel}"); seen.add(rel)
        if item.get("verify") is False: skipped.append(rel); continue
        try: p=safe_source_file(root,rel)
        except ValueError:
            if rel in optional: skipped.append(rel); continue
            raise
        data=p.read_bytes()
        require(len(data)==int(item.get("bytes",-1)) and git_blob_sha(data)==item.get("gitBlobSha"),f"Candidate file integrity mismatch: {rel}")
        verified.append(rel)
    require({"index.html","health.txt","build-info.json"}.issubset(set(verified)),"Required Emergency runtime files missing")
    return m,mb,verified,skipped,sorted(emergency_ns),sorted(main_ns)


def inject_mount(doc):
    if 'id="nu-pack-gate-mount"' in doc:return doc
    menu=re.search(r'(<button\b[^>]*id=["\']menu-open["\'][\s\S]*?</button>)',doc,re.I)
    mount='<div id="nu-pack-gate-mount" hidden aria-live="polite"></div>'
    if menu:return doc[:menu.end()]+mount+doc[menu.end():]
    header=re.search(r"</header\s*>",doc,re.I);require(header is not None,"Home header/menu anchor missing")
    return doc[:header.start()]+mount+doc[header.start():]


def inject_gate(doc,css,js):
    if css not in doc:
        h=re.search(r"</head\s*>",doc,re.I);require(h is not None,"Runtime index has no head")
        doc=doc[:h.start()]+f'<link rel="stylesheet" href="{css}">'+doc[h.start():]
    if js not in doc:
        b=re.search(r"</body\s*>",doc,re.I);require(b is not None,"Runtime index has no body")
        doc=doc[:b.start()]+f'<script src="{js}" defer></script>'+doc[b.start():]
    return doc


def inject_entry(doc):
    if "./pack-gate-entry.js" in doc:return doc
    h=re.search(r"<head\b[^>]*>",doc,re.I);require(h is not None,"Emergency page has no head")
    return doc[:h.end()]+'<style>html[data-nu-gate-pending]{visibility:hidden!important}</style><script src="./pack-gate-entry.js"></script>'+doc[h.end():]


def verify_refs(slot, pages):
    slot=Path(slot).resolve()
    for page in pages:
        doc=page.read_text(encoding="utf-8")
        for value in re.findall(r"""(?:src|href)\s*=\s*["']([^"']+)["']""",doc,re.I):
            value=value.strip()
            if not value or value.startswith(("#","http:","https:","//","data:","mailto:","tel:","javascript:")):continue
            if value in ("../pack-gate.js","../pack-gate.css"):
                require((slot.parent/value[3:]).is_file(),f"Shared Gate Pack asset missing: {value}");continue
            require(not value.startswith("/"),f"Root-absolute Emergency reference forbidden: {page.name} -> {value}")
            clean=value.split("?",1)[0].split("#",1)[0]
            if not clean:continue
            target=(page.parent/clean).resolve()
            try:target.relative_to(slot)
            except Exception:fail(f"Emergency reference escapes slot: {page.name} -> {value}")
            require(target.exists(),f"Emergency local reference missing: {page.name} -> {value}")


def build(args):
    product=read_json(args.product_manifest); evidence=read_json(args.evidence)
    main,e,gate=check_activation(product,evidence)
    main_root=Path(args.main_root).resolve(); out=Path(args.out).resolve(); eroot=Path(args.emergency_root).resolve(); proot=Path(args.product_root).resolve()
    require(main_root==out,"Main publication root and output root must be the same fresh directory")
    require((out/"index.html").is_file(),"Main publication index missing")
    require(not (out/"emergency").exists() and not (out/"qa-pack-registry.json").exists(),"Refusing to overwrite stale QA slot")
    main_build=read_json(out/"build-info.json")
    require(main_build.get("packCommit")==main.get("packCommit"),"Main build identity mismatch")
    require(main_build.get("runtimeMachineQa",{}).get("status")=="PASS" and main_build.get("runtimeMachineQa",{}).get("commit")==main.get("packCommit"),"Main same-SHA QA missing")
    m,mb,verified,skipped,emergency_ns,main_ns=validate_candidate(eroot,e)
    manifest_sha=sha256(mb); eout=out/"emergency"; eout.mkdir()
    copied=[]; metadata={".nojekyll","sitemap.xml","robots.txt"}
    for rel in verified:
        if PurePosixPath(rel).name in metadata:continue
        src=safe_source_file(eroot,rel); dst=eout.joinpath(*PurePosixPath(rel).parts); dst.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(src,dst); copied.append(rel)
    shutil.copy2(eroot/"emergency-pack-manifest.json",eout/"emergency-pack-manifest.json")
    qa=eout/"qa";qa.mkdir()
    for name in ("CANDIDATE-CHANGE-SUMMARY-fa.md","MANUAL-QA-CHECKLIST-fa.md"):
        src=eroot/name;require(src.is_file(),f"Tester resource missing: {name}");shutil.copy2(src,qa/name)
    assets={"pack-gate.js":proot/"pack-hub"/"pack-gate.js","pack-gate.css":proot/"pack-hub"/"pack-gate.css","pack-gate-entry.js":proot/"pack-hub"/"pack-gate-entry.js"}
    for name,src in assets.items():require(src.is_file(),f"Product Gate Pack asset missing: {name}")
    shutil.copy2(assets["pack-gate.js"],out/"pack-gate.js");shutil.copy2(assets["pack-gate.css"],out/"pack-gate.css");shutil.copy2(assets["pack-gate-entry.js"],eout/"pack-gate-entry.js")
    mi=out/"index.html";mi.write_text(inject_gate(inject_mount(mi.read_text(encoding="utf-8")),"./pack-gate.css","./pack-gate.js"),encoding="utf-8")
    pages=[]
    for page in eout.rglob("*.html"):
        if page.relative_to(eout).parts[0]=="qa":continue
        doc=inject_entry(page.read_text(encoding="utf-8"))
        if page==eout/"index.html":doc=inject_gate(inject_mount(doc),"../pack-gate.css","../pack-gate.js")
        page.write_text(doc,encoding="utf-8");pages.append(page)
    ei=eout/"index.html";require(ei.is_file(),"Emergency runtime index missing")
    require("<iframe" not in ei.read_text(encoding="utf-8").lower(),"Public Emergency entry must not use iframe")
    require(not (eout/"emergency-demo.html").exists(),"Local QA wrapper must not be published")
    verify_refs(eout,pages)
    dm=m.get("dataModel") or {};storage_keys=emergency_ns
    storage_prefixes=sorted(set(emergency_ns+["nu-emergency-","nu_emergency_","nu.emergency."]))
    cache=sorted({str(v) for k,v in dm.items() if isinstance(v,str) and ("Cache" in k or k.endswith("Prefix")) and v.startswith(("nu-emergency-","nu_emergency_","nu.emergency."))})
    registry={"schema":"NUGS-QA-PACK-REGISTRY/1","status":"ACTIVE",
      "main":{"packCommit":main["packCommit"],"sourceCommit":main["sourceCommit"],"machineQaStatus":"PASS","runIds":main.get("machineQaRunIds",[])},
      "emergency":{"status":"ACTIVE","candidateId":e["candidateId"],"candidateVersion":e["candidateVersion"],"packCommit":e["packCommit"],
        "sourceRuntimeCommit":e["sourceRuntimeCommit"],"manifestSha256":manifest_sha,
        "machineQa":{"status":"PASS","runId":evidence["machineQa"]["runId"],"url":evidence["machineQa"]["url"]},
        "integrity":{"status":"PASS","runId":evidence["integrity"]["runId"],"url":evidence["integrity"]["url"]},
        "noDeployGuard":{"status":"PASS","runId":evidence["noDeployGuard"]["runId"],"url":evidence["noDeployGuard"]["url"]},
        "storageKeys":storage_keys,"storagePrefixes":storage_prefixes,"cachePrefixes":cache,
        "changeSummaryUrl":"emergency/qa/CANDIDATE-CHANGE-SUMMARY-fa.md","checklistUrl":"emergency/qa/MANUAL-QA-CHECKLIST-fa.md","reportUrl":e["reportUrl"]},
      "gatePack":{"status":"ACTIVE","homeOnly":True,"mainDefault":True,"singleDeployment":True,"noIframe":True,"oneRuntimeAtATime":True,"inactivityHours":24}}
    (out/"qa-pack-registry.json").write_text(json.dumps(registry,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    passport={"candidateId":e["candidateId"],"candidateVersion":e["candidateVersion"],"candidateCommit":e["packCommit"],"packCommit":e["packCommit"],
      "sourceRuntimeCommit":e["sourceRuntimeCommit"],"manifestSha256":manifest_sha,"verifiedRuntimeFiles":len(verified),
      "publishedRuntimeFiles":len(copied),"machineQaRunId":evidence["machineQa"]["runId"],"integrityRunId":evidence["integrity"]["runId"],
      "noDeployGuardRunId":evidence["noDeployGuard"]["runId"]}
    (eout/"pack-passport.json").write_text(json.dumps(passport,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    rows=[("Candidate ID",e["candidateId"]),("Candidate version",e["candidateVersion"]),("Exact candidate SHA",e["packCommit"]),
      ("Runtime refresh source",e["sourceRuntimeCommit"]),("Main reference SHA",main["packCommit"]),("Manifest SHA-256",manifest_sha),
      ("Machine QA",f'PASS — run {evidence["machineQa"]["runId"]}'),("Integrity",f'PASS — run {evidence["integrity"]["runId"]}'),
      ("No-Deploy",f'PASS — run {evidence["noDeployGuard"]["runId"]}')]
    table="".join(f"<tr><th>{html.escape(k)}</th><td>{html.escape(str(v))}</td></tr>" for k,v in rows)
    links=[("Change summary","CANDIDATE-CHANGE-SUMMARY-fa.md"),("Human QA checklist","MANUAL-QA-CHECKLIST-fa.md"),
      ("Machine QA",evidence["machineQa"]["url"]),("Integrity",evidence["integrity"]["url"]),("No-Deploy",evidence["noDeployGuard"]["url"]),("Tester report",e["reportUrl"])]
    link_html="".join(f'<li><a href="{html.escape(href,quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(label)}</a></li>' for label,href in links)
    page=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Emergency QA details</title><style>body{{margin:0;padding:24px;background:#0b1422;color:#edf4ff;font:15px/1.6 system-ui}}main{{max-width:760px;margin:auto}}table{{width:100%;border-collapse:collapse;margin:18px 0}}th,td{{padding:9px;border-bottom:1px solid #30415b;text-align:left;overflow-wrap:anywhere}}th{{width:32%;color:#bfd8f7}}a{{color:#a9d2ff}}.note{{padding:12px;border:1px solid #8a7040;border-radius:10px;background:#2a2111}}</style></head><body><main><h1>Emergency Live-Pack — QA details</h1><p class="note">Machine evidence and candidate identity only. This is not Human Acceptance, owner approval, merge authorization or release approval.</p><table>{table}</table><h2>Tester resources</h2><ul>{link_html}</ul><p><a href="../index.html">Return to Emergency Home</a> · <a href="../../index.html">Return to Main</a></p></main></body></html>'
    (qa/"index.html").write_text(page,encoding="utf-8")
    report={"status":"PASS","mainCommit":main["packCommit"],"candidateCommit":e["packCommit"],"candidateId":e["candidateId"],
      "manifestSha256":manifest_sha,"verifiedCandidateFiles":len(verified),"publishedCandidateFiles":len(copied),"skippedCandidateFiles":skipped,
      "storageNamespaces":storage_keys,"mainNamespaces":main_ns,"noIframe":True,"singleDeployment":True,"oneRuntimeAtATime":True}
    rp=Path(args.report) if args.report else out/"same-origin-gate-pack-build-report.json";rp.parent.mkdir(parents=True,exist_ok=True);rp.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False,indent=2));return report


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--main-root",required=True);p.add_argument("--emergency-root",required=True);p.add_argument("--product-root",default=".")
    p.add_argument("--product-manifest",required=True);p.add_argument("--evidence",required=True);p.add_argument("--out",required=True);p.add_argument("--report")
    a=p.parse_args()
    try:build(a)
    except Exception as exc:print(f"GATE-PACK-BUILD-FAILED: {type(exc).__name__}: {exc}",file=sys.stderr);return 1
    return 0
if __name__=="__main__":raise SystemExit(main())
