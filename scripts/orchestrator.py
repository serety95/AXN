#!/usr/bin/env python3
"""AXN Single Source of Truth (SSOT) Multi-Scope Agent Orchestrator.

Resolves, routes, scaffolds, renders, and validates AI agent orchestration
across all scopes in strict precedence order:
  1. global        (<AXN_ROOT>/config/orchestrator.json)
  2. local         (~/.axn/local.orchestrator.json or --local-config)
  3. project       (<project>/.axn/orchestrator.json)
  4. project-local (<project>/.axn/orchestrator.local.json)

Zero external dependencies (Python 3 stdlib only).
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

AXN_ROOT = Path(__file__).resolve().parent.parent
GLOBAL_CONFIG_PATH = AXN_ROOT / "config" / "orchestrator.json"
DEFAULT_LOCAL_CONFIG_PATH = Path.home() / ".axn" / "local.orchestrator.json"

VALID_TIERS = {"T0_local", "T1_scout", "T2_builder", "T3_architect"}
VALID_EFFORTS = {"low", "medium", "high"}
VALID_RUNTIMES = {"claude", "cursor", "codex", "gemini", "opencode", "agents"}
SCOPE_ORDER = {"global": 0, "local": 1, "project": 2, "project-local": 3}

PROJECT_PRESETS: Dict[str, Dict[str, Any]] = {
    "general": {
        "enabled_suites": ["core"],
        "defaults": {"lead_agent": "axn-orchestrator", "default_tier": "T2_builder"},
        "extra_guardrails": [],
        "verify_command": ".ai/verify.cmd",
        "local_agents_dirs": [],
        "local_skills_dirs": [],
    },
    "axis-ocr": {
        "enabled_suites": ["core", "axis-cv-math", "banking-pro-suite", "security"],
        "defaults": {"lead_agent": "axis-cv-math-master", "default_tier": "T2_builder"},
        "extra_guardrails": [
            "pdpl-law151-pii-egress-guard",
            "egyptian-nid-luhn-prohibition-guard",
            "zero-regression-paired-gate",
            "no-raw-image-persistence",
            "no-runtime-weight-updates",
        ],
        "verify_command": "npm run verify:fast",
        "local_agents_dirs": [".github/agents"],
        "local_skills_dirs": [".github/skills"],
    },
    "banking": {
        "enabled_suites": ["core", "banking-pro-suite", "security"],
        "defaults": {"lead_agent": "banking-orchestrator-agent", "default_tier": "T2_builder"},
        "extra_guardrails": [
            "pdpl-law151-pii-egress-guard",
            "egyptian-nid-luhn-prohibition-guard",
            "tafqeet-numeric-reconciliation-gate",
            "gate-sequence-blocker-enforcer",
        ],
        "verify_command": ".ai/verify.cmd",
        "local_agents_dirs": [],
        "local_skills_dirs": [],
    },
    "security": {
        "enabled_suites": ["core", "security"],
        "defaults": {"lead_agent": "security-reviewer", "default_tier": "T3_architect"},
        "extra_guardrails": ["pre-merge-adversarial-audit"],
        "verify_command": ".ai/verify.cmd",
        "local_agents_dirs": [],
        "local_skills_dirs": [],
    },
}


def load_json(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict):
        raise ValueError(f"{path}: root must be a JSON object")
    return data


def discover_project_root(start: Optional[str]) -> Optional[Path]:
    if not start:
        return None
    cur = Path(start).resolve()
    if cur.is_file():
        cur = cur.parent
    for candidate in [cur, *cur.parents]:
        if (candidate / ".axn" / "orchestrator.json").is_file():
            return candidate
        if (candidate / ".axn" / "orchestrator.local.json").is_file():
            return candidate
    return cur


def load_scope_layers(
    project_dir: Optional[str] = None,
    local_config: Optional[str] = None,
    global_config: Optional[str] = None,
) -> Tuple[List[Tuple[str, Path, Dict[str, Any]]], Optional[Path]]:
    g_path = Path(global_config).resolve() if global_config else GLOBAL_CONFIG_PATH
    if not g_path.is_file():
        raise FileNotFoundError(f"Global AXN orchestrator config not found: {g_path}")

    layers: List[Tuple[str, Path, Dict[str, Any]]] = [("global", g_path, load_json(g_path))]

    env_local = os.environ.get("AXN_LOCAL_ORCHESTRATOR")
    l_path = (
        Path(local_config).expanduser().resolve()
        if local_config
        else (Path(env_local).expanduser().resolve() if env_local else DEFAULT_LOCAL_CONFIG_PATH)
    )
    if l_path.is_file():
        layers.append(("local", l_path, load_json(l_path)))

    proj_root = discover_project_root(project_dir)
    if proj_root is not None:
        p_path = proj_root / ".axn" / "orchestrator.json"
        if p_path.is_file():
            layers.append(("project", p_path, load_json(p_path)))
        pl_path = proj_root / ".axn" / "orchestrator.local.json"
        if pl_path.is_file():
            layers.append(("project-local", pl_path, load_json(pl_path)))

    return layers, proj_root


def dedupe_preserve(items: List[str]) -> List[str]:
    seen: Set[str] = set()
    out: List[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out


def merge_layers(
    layers: List[Tuple[str, Path, Dict[str, Any]]],
    proj_root: Optional[Path],
) -> Dict[str, Any]:
    defaults: Dict[str, Any] = {}
    defaults_provenance: Dict[str, str] = {}
    suites: Dict[str, Dict[str, Any]] = {}
    enabled_suites: List[str] = []
    disabled_suites: Set[str] = set()
    rules_by_id: Dict[str, Dict[str, Any]] = {}
    guardrails: List[str] = []
    project_meta: Dict[str, Any] = {}
    active_scopes: List[Dict[str, str]] = []
    delegation_rules_dir: Optional[str] = None

    for scope_name, path, doc in layers:
        active_scopes.append({"scope": scope_name, "path": str(path)})

        if isinstance(doc.get("delegation_rules_dir"), str) and doc["delegation_rules_dir"].strip():
            delegation_rules_dir = doc["delegation_rules_dir"].strip()

        if isinstance(doc.get("project"), dict):
            project_meta.update(doc["project"])

        if isinstance(doc.get("defaults"), dict):
            for k, v in doc["defaults"].items():
                defaults[k] = v
                defaults_provenance[k] = scope_name

        if isinstance(doc.get("suites"), dict):
            for sid, sdef in doc["suites"].items():
                if sid in suites:
                    merged_suite = dict(suites[sid])
                    merged_suite.update(sdef)
                    if "agents" in sdef and "agents" in suites[sid]:
                        merged_suite["agents"] = dedupe_preserve(
                            list(suites[sid]["agents"]) + list(sdef["agents"])
                        )
                    if "skills" in sdef and "skills" in suites[sid]:
                        merged_suite["skills"] = dedupe_preserve(
                            list(suites[sid]["skills"]) + list(sdef["skills"])
                        )
                    suites[sid] = merged_suite
                else:
                    suites[sid] = dict(sdef)

        for sid in doc.get("enabled_suites", []):
            if sid not in enabled_suites:
                enabled_suites.append(sid)
            disabled_suites.discard(sid)

        for sid in doc.get("disabled_suites", []):
            disabled_suites.add(sid)

        # Immutable guardrails are strictly monotonic union: child scopes can only add.
        for g in doc.get("immutable_guardrails", []):
            if g not in guardrails:
                guardrails.append(g)
        for g in doc.get("extra_guardrails", []):
            if g not in guardrails:
                guardrails.append(g)

        for rule in doc.get("routing_rules", []):
            rid = rule["id"]
            enriched = dict(rule)
            enriched["_scope"] = scope_name
            rules_by_id[rid] = enriched

    final_enabled_suites = [s for s in enabled_suites if s not in disabled_suites]
    sorted_rules = sorted(
        rules_by_id.values(),
        key=lambda r: (int(r.get("priority", 0)), SCOPE_ORDER.get(r.get("_scope", "global"), 0)),
        reverse=True,
    )

    active_agents: List[str] = []
    active_skills: List[str] = []
    for sid in final_enabled_suites:
        sdef = suites.get(sid)
        if not sdef:
            continue
        active_agents.extend(sdef.get("agents", []))
        active_skills.extend(sdef.get("skills", []))
    if defaults.get("lead_agent"):
        active_agents.insert(0, defaults["lead_agent"])

    delegation_rule_files: List[str] = []
    if delegation_rules_dir:
        d_path = AXN_ROOT / delegation_rules_dir
        if d_path.is_dir():
            delegation_rule_files = sorted(
                f"{delegation_rules_dir}/{p.name}"
                for p in d_path.glob("*.md")
                if p.name.lower() != "readme.md"
            )

    return {
        "version": layers[0][2].get("version", "1.0.0"),
        "axn_root": str(AXN_ROOT),
        "project_root": str(proj_root) if proj_root else None,
        "active_scopes": active_scopes,
        "project": project_meta,
        "delegation_rules_dir": delegation_rules_dir,
        "delegation_rules": delegation_rule_files,
        "defaults": defaults,
        "defaults_provenance": defaults_provenance,
        "enabled_suites": final_enabled_suites,
        "active_agents": dedupe_preserve(active_agents),
        "active_skills": dedupe_preserve(active_skills),
        "immutable_guardrails": guardrails,
        "suites": suites,
        "routing_rules": sorted_rules,
    }


def collect_known_assets(resolved: Dict[str, Any]) -> Tuple[Set[str], Set[str]]:
    known_agents: Set[str] = set()
    known_skills: Set[str] = set()

    axn_agents_dir = AXN_ROOT / "agents"
    if axn_agents_dir.is_dir():
        for f in axn_agents_dir.glob("*.md"):
            known_agents.add(f.stem)

    axn_skills_dir = AXN_ROOT / "skills"
    if axn_skills_dir.is_dir():
        for d in axn_skills_dir.iterdir():
            if d.is_dir() and (d / "SKILL.md").is_file():
                known_skills.add(d.name)

    proj_root_str = resolved.get("project_root")
    proj_meta = resolved.get("project") or {}
    if proj_root_str:
        proj_root = Path(proj_root_str)
        for rel in proj_meta.get("local_agents_dirs", []):
            p = proj_root / rel
            if p.is_dir():
                for f in p.glob("*.md"):
                    stem = f.name[:-len(".agent.md")] if f.name.endswith(".agent.md") else f.stem
                    known_agents.add(stem)
        for rel in proj_meta.get("local_skills_dirs", []):
            p = proj_root / rel
            if p.is_dir():
                for d in p.iterdir():
                    if d.is_dir() and (d / "SKILL.md").is_file():
                        known_skills.add(d.name)

    return known_agents, known_skills


def validate_resolved(
    resolved: Dict[str, Any],
    global_doc: Dict[str, Any],
) -> List[str]:
    errors: List[str] = []
    known_agents, known_skills = collect_known_assets(resolved)

    defaults = resolved.get("defaults", {})
    if defaults.get("default_tier") and defaults["default_tier"] not in VALID_TIERS:
        errors.append(f"Invalid default_tier: {defaults['default_tier']}")
    if defaults.get("default_subagent_tier") and defaults["default_subagent_tier"] not in VALID_TIERS:
        errors.append(f"Invalid default_subagent_tier: {defaults['default_subagent_tier']}")
    if defaults.get("default_effort") and defaults["default_effort"] not in VALID_EFFORTS:
        errors.append(f"Invalid default_effort: {defaults['default_effort']}")
    for rt in defaults.get("active_runtimes", []):
        if rt not in VALID_RUNTIMES:
            errors.append(f"Invalid runtime in active_runtimes: {rt}")

    lead = defaults.get("lead_agent")
    if lead and lead not in known_agents:
        errors.append(f"defaults.lead_agent '{lead}' not found in AXN or project agents")

    for sid in resolved.get("enabled_suites", []):
        if sid not in resolved.get("suites", {}):
            errors.append(f"enabled_suites references unknown suite '{sid}'")

    for sid, sdef in resolved.get("suites", {}).items():
        if sdef.get("lead_agent") not in known_agents:
            errors.append(f"suite '{sid}' lead_agent '{sdef.get('lead_agent')}' not found")
        for a in sdef.get("agents", []):
            if a not in known_agents:
                errors.append(f"suite '{sid}' references unknown agent '{a}'")
        for s in sdef.get("skills", []):
            if s not in known_skills:
                errors.append(f"suite '{sid}' references unknown skill '{s}'")

    for rule in resolved.get("routing_rules", []):
        rid = rule.get("id", "<missing-id>")
        if rule.get("suite") and rule["suite"] not in resolved.get("suites", {}):
            errors.append(f"routing_rule '{rid}' references unknown suite '{rule['suite']}'")
        if rule.get("lead_agent") not in known_agents:
            errors.append(f"routing_rule '{rid}' references unknown lead_agent '{rule.get('lead_agent')}'")
        for a in rule.get("specialist_agents", []):
            if a not in known_agents:
                errors.append(f"routing_rule '{rid}' references unknown specialist_agent '{a}'")
        for s in rule.get("skills", []):
            if s not in known_skills:
                errors.append(f"routing_rule '{rid}' references unknown skill '{s}'")
        if rule.get("tier") and rule["tier"] not in VALID_TIERS:
            errors.append(f"routing_rule '{rid}' has invalid tier '{rule['tier']}'")
        if rule.get("effort") and rule["effort"] not in VALID_EFFORTS:
            errors.append(f"routing_rule '{rid}' has invalid effort '{rule['effort']}'")

    global_guardrails = set(global_doc.get("immutable_guardrails", []))
    effective_guardrails = set(resolved.get("immutable_guardrails", []))
    missing_guardrails = sorted(global_guardrails - effective_guardrails)
    if missing_guardrails:
        errors.append(f"Global immutable_guardrails missing from effective plan: {missing_guardrails}")

    dr_dir = resolved.get("delegation_rules_dir")
    if dr_dir:
        dr_path = AXN_ROOT / dr_dir
        if not dr_path.is_dir():
            errors.append(f"delegation_rules_dir '{dr_dir}' does not exist under AXN root")
        elif not resolved.get("delegation_rules"):
            errors.append(f"delegation_rules_dir '{dr_dir}' contains no rule markdown files")

    return errors


def route_task(
    resolved: Dict[str, Any],
    task_text: str,
    task_type: Optional[str] = None,
    stack: Optional[str] = None,
) -> Dict[str, Any]:
    text_lower = (task_text or "").lower()
    task_type_lower = (task_type or "").lower().strip()
    stack_lower = (stack or "").lower().strip()
    enabled_set = set(resolved.get("enabled_suites", []))

    best_rule: Optional[Dict[str, Any]] = None
    best_score = (-1, -1, -1)
    best_reasons: List[str] = []

    for rule in resolved.get("routing_rules", []):
        suite = rule.get("suite")
        if suite and suite not in enabled_set:
            continue

        match = rule.get("match") or {}
        kw_hits = [
            kw for kw in match.get("keywords", [])
            if re.search(r"(?<![a-z0-9_-])" + re.escape(kw.lower()) + r"(?![a-z0-9_-])", text_lower)
        ]
        tt_hit = bool(task_type_lower and task_type_lower in [t.lower() for t in match.get("task_types", [])])
        st_hit = bool(stack_lower and stack_lower in [s.lower() for s in match.get("stacks", [])])

        match_points = len(kw_hits) * 10 + (15 if tt_hit else 0) + (5 if st_hit else 0)
        if match_points == 0:
            continue

        score = (
            match_points + int(rule.get("priority", 0)),
            int(rule.get("priority", 0)),
            SCOPE_ORDER.get(rule.get("_scope", "global"), 0),
        )
        if score > best_score:
            best_score = score
            best_rule = rule
            reasons = []
            if kw_hits:
                reasons.append(f"keywords={kw_hits}")
            if tt_hit:
                reasons.append(f"task_type={task_type_lower}")
            if st_hit:
                reasons.append(f"stack={stack_lower}")
            best_reasons = reasons

    defaults = resolved.get("defaults", {})
    if best_rule:
        return {
            "matched_rule": best_rule["id"],
            "matched_scope": best_rule.get("_scope", "global"),
            "matched_suite": best_rule.get("suite"),
            "match_reasons": best_reasons,
            "lead_agent": best_rule["lead_agent"],
            "specialist_agents": list(best_rule.get("specialist_agents", [])),
            "skills": list(best_rule.get("skills", [])),
            "tier": best_rule.get("tier") or defaults.get("default_tier", "T2_builder"),
            "effort": best_rule.get("effort") or defaults.get("default_effort", "medium"),
            "guardrails": resolved.get("immutable_guardrails", []),
            "active_scopes": [s["scope"] for s in resolved.get("active_scopes", [])],
            "verify_command": (resolved.get("project") or {}).get("verify_command", ".ai/verify.cmd"),
        }

    return {
        "matched_rule": "fallback-default",
        "matched_scope": resolved.get("defaults_provenance", {}).get("lead_agent", "global"),
        "matched_suite": "core",
        "match_reasons": ["default-fallback"],
        "lead_agent": defaults.get("lead_agent", "axn-orchestrator"),
        "specialist_agents": ["code-reviewer"],
        "skills": ["roi-loop-orchestrator"],
        "tier": defaults.get("default_tier", "T2_builder"),
        "effort": defaults.get("default_effort", "medium"),
        "guardrails": resolved.get("immutable_guardrails", []),
        "active_scopes": [s["scope"] for s in resolved.get("active_scopes", [])],
        "verify_command": (resolved.get("project") or {}).get("verify_command", ".ai/verify.cmd"),
    }


def render_markdown(resolved: Dict[str, Any]) -> str:
    defaults = resolved.get("defaults", {})
    proj = resolved.get("project") or {}
    scopes = " -> ".join(s["scope"] for s in resolved.get("active_scopes", []))
    title = proj.get("name") or "AXN Global Orchestration"
    lines = [
        f"# {title} — Effective Agent Orchestration Plan",
        "",
        "<!-- Generated by AXN scripts/orchestrator.py. Edit config/orchestrator.json, ~/.axn/local.orchestrator.json, or .axn/orchestrator.json instead. -->",
        "",
        f"- **Active scope chain:** `{scopes}`",
        f"- **Lead orchestrator:** `{defaults.get('lead_agent', 'axn-orchestrator')}`",
        f"- **Default tier / subagent tier / effort:** `{defaults.get('default_tier')}` / `{defaults.get('default_subagent_tier')}` / `{defaults.get('default_effort')}`",
        f"- **Active runtimes:** `{', '.join(defaults.get('active_runtimes', []))}`",
        f"- **Enabled suites:** `{', '.join(resolved.get('enabled_suites', []))}`",
        f"- **Verify command:** `{proj.get('verify_command', '.ai/verify.cmd')}`",
        "",
        "## Active Routing Rules",
        "",
        "| Priority | Rule ID | Scope | Suite | Lead Agent | Tier / Effort |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    enabled_set = set(resolved.get("enabled_suites", []))
    for rule in resolved.get("routing_rules", []):
        if rule.get("suite") and rule["suite"] not in enabled_set:
            continue
        lines.append(
            f"| {rule.get('priority', 0)} | `{rule['id']}` | `{rule.get('_scope', 'global')}` | "
            f"`{rule.get('suite', '*')}` | `{rule['lead_agent']}` | "
            f"`{rule.get('tier', defaults.get('default_tier'))}` / `{rule.get('effort', defaults.get('default_effort'))}` |"
        )
    lines.extend([
        "",
        "## Delegation Rules",
        "",
        ", ".join(f"`{r}`" for r in resolved.get("delegation_rules", [])) or "_none_",
        "",
        "## Immutable Guardrails",
        "",
        ", ".join(f"`{g}`" for g in resolved.get("immutable_guardrails", [])),
        "",
    ])
    return "\n".join(lines)


def init_project(target_dir: str, preset: str, name: Optional[str], force: bool) -> Path:
    if preset not in PROJECT_PRESETS:
        raise ValueError(f"Unknown preset '{preset}'. Choose from: {sorted(PROJECT_PRESETS)}")
    p_dir = Path(target_dir).resolve()
    axn_dir = p_dir / ".axn"
    out_file = axn_dir / "orchestrator.json"
    if out_file.exists() and not force:
        raise FileExistsError(f"{out_file} already exists (pass --force to overwrite)")

    spec = PROJECT_PRESETS[preset]
    project_name = name or p_dir.name
    project_id = re.sub(r"[^a-z0-9-]+", "-", project_name.lower()).strip("-") or "project"

    manifest = {
        "version": "1.0.0",
        "scope": "project",
        "project": {
            "id": project_id,
            "name": project_name,
            "preset": preset,
            "verify_command": spec["verify_command"],
            "local_agents_dirs": spec["local_agents_dirs"],
            "local_skills_dirs": spec["local_skills_dirs"],
        },
        "defaults": spec["defaults"],
        "enabled_suites": spec["enabled_suites"],
        "extra_guardrails": spec["extra_guardrails"],
        "routing_rules": [],
    }

    axn_dir.mkdir(parents=True, exist_ok=True)
    with out_file.open("w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2)
        fh.write("\n")

    gitignore = axn_dir / ".gitignore"
    if not gitignore.exists():
        gitignore.write_text("# Personal project-local overrides (never commit)\norchestrator.local.json\n", encoding="utf-8")

    return out_file


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="AXN Single Source of Truth Multi-Scope Orchestrator")
    sub = parser.add_subparsers(dest="cmd", required=True)

    for cname in ("resolve", "check", "render"):
        p = sub.add_parser(cname)
        p.add_argument("--project", help="Project repository directory (searches upward for .axn/orchestrator.json)")
        p.add_argument("--local-config", help="Override machine-local orchestrator config path")
        p.add_argument("--global-config", help="Override global AXN orchestrator config path")
        if cname == "resolve":
            p.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")
        if cname == "render":
            p.add_argument("--out", help="Write rendered Markdown plan to file instead of stdout")

    p_route = sub.add_parser("route")
    p_route.add_argument("--task", required=True, help="Task description or prompt summary to route")
    p_route.add_argument("--task-type", help="Canonical task type from config/cost-tiers.yaml")
    p_route.add_argument("--stack", help="Primary stack hint (e.g. rust, wasm, ocr, banking, python, typescript)")
    p_route.add_argument("--project", help="Project repository directory")
    p_route.add_argument("--local-config", help="Override machine-local orchestrator config path")
    p_route.add_argument("--global-config", help="Override global AXN orchestrator config path")
    p_route.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")

    p_init = sub.add_parser("init-project")
    p_init.add_argument("directory", help="Target project root directory")
    p_init.add_argument("--preset", default="general", choices=sorted(PROJECT_PRESETS.keys()))
    p_init.add_argument("--name", help="Project display name")
    p_init.add_argument("--force", action="store_true", help="Overwrite existing .axn/orchestrator.json")

    args = parser.parse_args(argv)

    if args.cmd == "init-project":
        out = init_project(args.directory, args.preset, args.name, args.force)
        print(f"Initialized project orchestrator: {out}")
        return 0

    layers, proj_root = load_scope_layers(args.project, args.local_config, args.global_config)
    resolved = merge_layers(layers, proj_root)

    if args.cmd == "check":
        errors = validate_resolved(resolved, layers[0][2])
        if errors:
            for err in errors:
                print(f"[FAIL] {err}", file=sys.stderr)
            return 1
        scope_list = " -> ".join(s["scope"] for s in resolved["active_scopes"])
        print(
            f"[PASS] AXN orchestrator valid ({scope_list}; "
            f"{len(resolved['suites'])} suites, {len(resolved['routing_rules'])} rules, "
            f"{len(resolved['immutable_guardrails'])} immutable guardrails)"
        )
        return 0

    if args.cmd == "resolve":
        if args.as_json:
            print(json.dumps(resolved, indent=2))
        else:
            print(render_markdown(resolved))
        return 0

    if args.cmd == "render":
        md = render_markdown(resolved)
        if args.out:
            out_path = Path(args.out)
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(md, encoding="utf-8")
            print(f"Rendered orchestration plan to {out_path}")
        else:
            print(md)
        return 0

    if args.cmd == "route":
        decision = route_task(resolved, args.task, args.task_type, args.stack)
        if args.as_json:
            print(json.dumps(decision, indent=2))
        else:
            print(f"Rule:       {decision['matched_rule']} ({decision['matched_scope']})")
            print(f"Lead:       {decision['lead_agent']}")
            print(f"Specialists:{', '.join(decision['specialist_agents']) or 'none'}")
            print(f"Skills:     {', '.join(decision['skills'])}")
            print(f"Tier/Effort:{decision['tier']} / {decision['effort']}")
            print(f"Scopes:     {' -> '.join(decision['active_scopes'])}")
            print(f"Guardrails: {', '.join(decision['guardrails'])}")
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
