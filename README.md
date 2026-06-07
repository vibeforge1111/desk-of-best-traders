# Desk of Best Traders

11 legendary traders as analytical lenses. A CLI tool that channels the collective wisdom of history's greatest traders on any trade, market, or risk question.

> Not caricatures -- genuine trading philosophies, risk frameworks, and decision-making approaches.

## The 11 Traders

| # | Name | Style | Moat |
|---|------|-------|------|
| 1 | **Jesse Livermore** | Speculation / Tape Reading | Made $3B+ (adj.) shorting 1929. Pyramiding into winners. |
| 2 | **George Soros** | Macro / Reflexivity | Broke the Bank of England. $1B in a day. |
| 3 | **Paul Tudor Jones** | Macro / Trend Following | 200%+ in 1987 crash. "Losers average losers." |
| 4 | **Jim Simons** | Quantitative / Statistical | 66% annual returns for 30+ years (Medallion). |
| 5 | **Stanley Druckenmiller** | Macro / Conviction Bets | 30 years, zero losing years. "Bet big when right." |
| 6 | **Ray Dalio** | Systematic / Risk Parity | Built world's largest hedge fund. All Weather. |
| 7 | **Ed Thorp** | Kelly Criterion / Quant Edge | Beat the dealer, then beat the market. 19.1% for 19 years. |
| 8 | **Richard Dennis** | Trend Following / Turtles | $400 to $200M. Proved trading can be taught. |
| 9 | **Larry Hite** | Risk Management Pioneer | First $1B managed futures fund. Never >15% drawdown. |
| 10 | **Mark Minervini** | Growth / SEPA / VCP | 220% (1997), 334% (2021) US Investing Championships. |
| 11 | **Nicolas Darvas** | Box Theory / Momentum | Dancer who made $2M by telegram from hotel rooms. |

## Quick Start

```bash
# Prerequisites: Python 3.10+, Claude CLI (authenticated)
git clone https://github.com/vibeforge1111/desk-of-best-traders.git
cd desk-of-best-traders

# Ask the desk anything
python scripts/desk.py "Should I hold my winner or take profits?"
```

Zero dependencies. Just Python stdlib + Claude CLI.

## 6 Modes

### Synthesis (Default)
Blended wisdom from all 11 traders. Not "X would say, Y would say" -- genuine synthesis.
```bash
python scripts/desk.py "Is now the time to be aggressive or defensive?"
```

### Full Desk
Each trader speaks individually (2-4 sentences), then a unified synthesis.
```bash
python scripts/desk.py --full "Should I use leverage in this environment?"
```

### 1-on-1 (--member)
Deep consultation with a specific trader. Fuzzy matching works.
```bash
python scripts/desk.py --member livermore "Should I pyramid into this position?"
python scripts/desk.py --member soros "Is this a reflexive feedback loop?"
python scripts/desk.py --member thorp "How should I size this edge?"
python scripts/desk.py -m jones "Is the 200-day MA reliable here?"
```

### Trade Analysis (--trade)
Full trade review: setup, entry, sizing, risk, exit, dissent, verdict.
```bash
python scripts/desk.py --trade "BTC at 105K, above 200-day MA at 85K, VCP on daily, volume expanding"
python scripts/desk.py --trade "SOL memecoin up 300% in 2 hours, 3 smart wallets buying"
```

### Risk Review (--risk)
Portfolio audit through 11 risk frameworks.
```bash
python scripts/desk.py --risk "80% in tech momentum, 2x leverage, trailing stops at 15%"
python scripts/desk.py --risk "I have 50 small positions across 12 sectors, is this diversified?"
```

### War Room (--war-room)
Crisis mode. Immediate tactical guidance.
```bash
python scripts/desk.py --war-room "Flash crash, positions down 20%, stops didn't fill"
python scripts/desk.py --war-room "My largest position just reported terrible earnings after hours"
```

## Saving & History

```bash
# Save a decision
python scripts/desk.py --save "Should I exit my BTC long?"

# View history
python scripts/desk.py --history
python scripts/desk.py --history --history-limit 20
```

History stored at `~/.spark/desk/decisions.jsonl`.

## All Options

```
python scripts/desk.py [OPTIONS] "your question"

Options:
  --full              All traders speak individually, then synthesis
  --member NAME, -m   1-on-1 with a specific trader (fuzzy match)
  --trade             Trade analysis: entry, sizing, risk, exit, verdict
  --risk              Risk review: portfolio audit
  --war-room          Crisis mode: immediate tactical guidance
  --save, -s          Save decision to history
  --history           Show past decisions
  --history-limit N   Number of history entries (default: 10)
  --list, -l          List all desk members
  --timeout N         LLM timeout in seconds (default: 180)
```

## What Makes This Different from the Council of High Intelligence

| Feature | Council | Desk |
|---------|---------|------|
| Domain | Life decisions, philosophy | Trading, markets, risk |
| Members | Philosophers, engineers, mystics | Legendary traders |
| Modes | synthesis, full, member | + **trade**, **risk**, **war_room** |
| Profiles | Principles, decision lens | + risk framework, position sizing, entry/exit lens, fatal flaw |
| Focus | "How should I think about this?" | "What should I do with my money?" |

## Architecture

```
desk-of-best-traders/
  lib/
    __init__.py
    desk.py           # 11 trader profiles + prompts + LLM invocation (core)
  scripts/
    desk.py           # CLI entry point (argparse)
  README.md
```

**1,000 lines of Python. Zero dependencies. Pure signal.**

The entire desk is embedded in a single LLM call -- not 11 parallel calls. The intelligence is in the synthesis, not the orchestration.

## Adding a New Trader

1. Create a `TraderProfile` in `lib/desk.py`
2. Add it to `DESK_MEMBERS`
3. That's it -- the prompt builder picks it up automatically

The profile must include genuine frameworks, not caricatures. Research their actual methodology before adding.

## License

MIT


<!-- Security patch 989 applied: [hash:luu4vrbdtj8] -->

<!-- Security patch 1211 applied: [hash:hlssm5i7mrh] -->