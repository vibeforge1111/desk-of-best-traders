#!/usr/bin/env python3
"""Desk of Best Traders - CLI

Consult 11 legendary traders on any trade, market, or risk question.

Usage:
    python scripts/desk.py "Should I buy this breakout?"
    python scripts/desk.py --full "Is this a bubble?"
    python scripts/desk.py --member livermore "Should I add to my winner?"
    python scripts/desk.py --trade "BTC breaking above 100K on volume, 200-day MA is at 85K"
    python scripts/desk.py --risk "I have 60% of my portfolio in tech momentum names"
    python scripts/desk.py --war-room "Flash crash happening, my positions are down 15% in an hour"
    python scripts/desk.py --list
    python scripts/desk.py --history
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib.desk import (
    consult_desk,
    list_members,
    load_history,
    save_decision,
)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Desk of Best Traders -- 11 legendary traders as analytical lenses",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Modes:
  (default)     Synthesis -- blended wisdom from all 11 traders
  --full        Each trader speaks individually, then synthesis
  --member NAME Deep 1-on-1 with a specific trader (fuzzy matching)
  --trade       Trade analysis: entry, sizing, risk, exit, verdict
  --risk        Risk review: portfolio audit through 11 risk frameworks
  --war-room    Crisis mode: immediate tactical guidance

Examples:
  desk.py "Should I cut my losing position or hold?"
  desk.py --member soros "Is this a reflexive feedback loop?"
  desk.py --trade "ETH at 3500, 200-day MA at 3200, VCP forming on daily"
  desk.py --risk "80% in one sector, 2x leverage, no stops"
  desk.py --war-room "Market gapping down 8%, my stops didn't fill"
  desk.py --member thorp "How should I size this edge?"
""",
    )
    parser.add_argument("question", nargs="*", help="Question for the desk")
    parser.add_argument("--full", action="store_true", help="All traders speak individually")
    parser.add_argument("--member", "-m", type=str, help="Consult one trader (fuzzy match)")
    parser.add_argument("--trade", action="store_true", help="Trade analysis mode")
    parser.add_argument("--risk", action="store_true", help="Risk review mode")
    parser.add_argument("--war-room", action="store_true", help="Crisis / war room mode")
    parser.add_argument("--save", "-s", action="store_true", help="Save decision to history")
    parser.add_argument("--history", action="store_true", help="Show past decisions")
    parser.add_argument("--history-limit", type=int, default=10, help="Number of history entries")
    parser.add_argument("--list", "-l", action="store_true", help="List all desk members")
    parser.add_argument("--timeout", type=int, default=180, help="LLM timeout in seconds")
    parser.add_argument("--version", action="store_true", help="Show version and exit")
    parser.add_argument("--json-output", action="store_true", help="Output response as JSON")
    parser.add_argument("--quiet", "-q", action="store_true", help="Suppress decorative output")

    args = parser.parse_args()

    # --version: show and exit
    if args.version:
        print("Desk of Best Traders CLI v2.1.0")
        print("11 legendary traders as analytical lenses")
        return

    # --list: show members
    if args.list:
        print(list_members())
        return

    # --history: show past decisions
    if args.history:
        entries = load_history(limit=args.history_limit)
        if not entries:
            if not args.quiet:
                print("\nNo decision history yet. Use --save to record decisions.\n")
            return

        if args.json_output:
            import json as _json
            print(_json.dumps([{
                "timestamp": d.timestamp,
                "mode": d.mode,
                "member": d.member,
                "question": d.question,
                "response_preview": d.response[:200],
                "elapsed_s": d.elapsed_s,
            } for d in entries], indent=2))
            return

        print(f"\n=== Desk Decision History ({len(entries)} entries) ===\n")
        for i, d in enumerate(entries, 1):
            mode_str = d.mode
            if d.member:
                mode_str = f"member: {d.member}"
            preview = d.response[:200].replace("\n", " ")
            ts_short = d.timestamp[:16].replace("T", " ")
            print(f"[{i}] {ts_short} ({mode_str}) [{d.elapsed_s}s]")
            print(f"    Q: {d.question[:100]}")
            print(f"    A: {preview}...")
            print()
        return

    # Need a question for everything else
    question = " ".join(args.question).strip()
    if not question:
        parser.print_help()
        return

    # Determine mode
    if args.member:
        mode = "member"
    elif args.full:
        mode = "full"
    elif args.trade:
        mode = "trade"
    elif args.risk:
        mode = "risk"
    elif args.war_room:
        mode = "war_room"
    else:
        mode = "synthesis"

    # Mode label for display
    mode_labels = {
        "synthesis": "DESK SYNTHESIS",
        "full": "FULL DESK SESSION",
        "member": f"1-ON-1: {args.member}",
        "trade": "TRADE ANALYSIS",
        "risk": "RISK REVIEW",
        "war_room": "WAR ROOM",
    }
    label = mode_labels.get(mode, mode.upper())
    if not args.quiet:
        print(f"\n{'=' * 60}")
        print(f"  DESK OF BEST TRADERS -- {label}")
        print(f"{'=' * 60}")
        print(f"\n  Q: {question}\n")
        print("  Consulting the desk...\n")

    # Consult
    decision = consult_desk(
        question=question,
        mode=mode,
        member=args.member,
        timeout=args.timeout,
    )

    # Display
    if decision.mode == "error":
        msg = f"  Error: {decision.response}\n"
        print(msg)
        return

    if args.json_output:
        import json as _json
        print(_json.dumps({
            "question": decision.question,
            "mode": decision.mode,
            "member": decision.member,
            "response": decision.response,
            "timestamp": decision.timestamp,
            "elapsed_s": decision.elapsed_s,
        }, indent=2))
        return

    print(decision.response)
    print(f"\n{'=' * 60}")
    print(f"  Elapsed: {decision.elapsed_s}s")
    print(f"{'=' * 60}\n")

    # Save if requested
    if args.save:
        save_decision(decision)
        print(f"  Saved to history. ({load_history(1)[0].timestamp[:16]})\n")


if __name__ == "__main__":
    main()
