import json
from pathlib import Path

BASE_DIR = Path("c:/Users/nitin/.earningreport")
BUS_DIR = BASE_DIR / "pre_agent_bus"
BUS_DIR.mkdir(exist_ok=True)
TRUTH_PATH = BASE_DIR / "ground_truth" / "AI_2026-12-02_truth.json"
truth = json.loads(TRUTH_PATH.read_text(encoding="utf-8"))

TICKER = "AI"
EARNINGS_DATE = "2026-12-02"

spot_price = float(truth["price_validation"]["yahoo_spot_price"])
short_float = float(truth["valuation_and_market"]["short_percent_of_float"])
opt_move_pct = float(truth["options_positioning"]["atm_implied_move_pct"])
opt_move_usd = float(truth["options_positioning"]["atm_straddle_usd"])
opt_iv_pct = float(truth["options_positioning"]["atm_implied_volatility_pct"])
put_call_ratio = float(truth["options_positioning"]["put_call_oi_ratio"])
avg_1d_move = float(truth["historical_earnings_track_record"]["avg_historical_1d_move_abs_pct"])
vol_delta = float(truth["historical_earnings_track_record"]["implied_vs_historical_move_delta_pct"])
mean_pt = float(truth["street_consensus_and_targets"]["target_mean_price"])
high_pt = float(truth["street_consensus_and_targets"]["target_high_price"])
low_pt = float(truth["street_consensus_and_targets"]["target_low_price"])
upside_to_pt = float(truth["street_consensus_and_targets"]["implied_upside_to_mean_pct"])
analyst_cnt = int(truth["street_consensus_and_targets"]["analyst_count"])
cons_rev = float(truth["schedule_verification"]["yahoo_consensus_revenue"])
cons_eps = float(truth["schedule_verification"]["yahoo_consensus_eps"])

bus_2a = {
    "ticker": TICKER,
    "earnings_date": EARNINGS_DATE,
    "agent": "Pre_KPI_Consensus_Agent (Agent 2A)",
    "model": "Gemini 3.8 Flash High Standard",
    "upcoming_quarter_label": "Q2 FY27E (Ended Oct 31, 2026)",
    "latest_reported_quarter_label": "Q1 FY27 (Ended Jul 31, 2026)",
    "headline_and_company_kpis": [
        {
            "metric": "Consolidated GAAP Revenue ($M)",
            "tooltip_title": "Total consolidated GAAP revenue across C3 Agentic AI subscriptions and professional services.",
            "tooltip_def": f"Consolidated GAAP Revenue ($M): C3.ai printed $52.38M in Q1 FY27 (-25.45% YoY, +1.51% QoQ). Management guided Q2 FY27 revenue to $51.0M-$55.0M ($53.0M midpoint); Yahoo consensus sits at ${cons_rev:.2f}M (-29.25% YoY vs $75.15M in Q2 FY26).",
            "q_minus_1_actual": "$52.38M",
            "q_minus_4_yoy_baseline": "$75.15M",
            "street_consensus_q0e": f"${cons_rev:.2f}M",
            "whisper_bogey_q0e": "$54.5M-$56.5M",
            "whisper_spread_display": "+2.5% to +6.3% Whisper",
            "bar_width_pct": 86,
            "hurdle_badge": "Top-Line Stabilization"
        },
        {
            "metric": "Non-GAAP Diluted EPS ($/sh)",
            "tooltip_title": "Non-GAAP net loss per share excluding $59.23M stock-based compensation and restructuring charges.",
            "tooltip_def": f"Non-GAAP Diluted EPS ($/sh): Consensus expects -${abs(cons_eps):.2f}/sh vs -$0.20 in Q1 FY27 and -$0.25 in Q2 FY26. C3.ai beat consensus EPS in 3 of the last 4 quarters (+5.29% avg surprise) as workforce reductions lowered cash opex.",
            "q_minus_1_actual": "-$0.20",
            "q_minus_4_yoy_baseline": "-$0.25",
            "street_consensus_q0e": f"-${abs(cons_eps):.2f}",
            "whisper_bogey_q0e": "-$0.17 to -$0.19",
            "whisper_spread_display": "+$0.02 to +$0.04 Beat",
            "bar_width_pct": 82,
            "hurdle_badge": "OpEx Restructuring"
        },
        {
            "metric": "Subscription Revenue Mix ($M / %)",
            "tooltip_title": "Recurring C3 Agentic AI software subscription revenue as a share of total quarterly revenue.",
            "tooltip_def": "Subscription Revenue Mix: Reached $49.20M (93.9% of total revenue) in Q1 FY27 vs $48.40M (93.8%) in Q4 FY26 and $70.20M (93.4%) in Q2 FY26. Combined Subscription + PES was $50.9M (97%).",
            "q_minus_1_actual": "$49.20M (93.9%)",
            "q_minus_4_yoy_baseline": "$70.20M (93.4%)",
            "street_consensus_q0e": "$49.8M-$50.5M (~94%)",
            "whisper_bogey_q0e": ">=$51.5M (>94% Mix)",
            "whisper_spread_display": "Core SaaS Durability",
            "bar_width_pct": 89,
            "hurdle_badge": "Revenue Quality"
        },
        {
            "metric": "Non-GAAP Gross Margin & OpLoss ($M)",
            "tooltip_title": "Non-GAAP gross margin (excluding SBC) and Non-GAAP operating loss vs management's Q2 guide.",
            "tooltip_def": "Margin & Operating Loss: Q1 FY27 Non-GAAP GM expanded to 50.0% (31.8% GAAP) as hosting/PES costs fell. Management guided Q2 FY27 Non-GAAP operating loss to $(34.5)M-$(42.5)M after cutting 26% of headcount.",
            "q_minus_1_actual": "50.0% GM / -$38.0M Est.",
            "q_minus_4_yoy_baseline": "~61% Non-GAAP GM",
            "street_consensus_q0e": "50%-52% GM / -$38.5M",
            "whisper_bogey_q0e": ">52% GM / >-$34.5M Loss",
            "whisper_spread_display": "$135M Cost-Cut Proof",
            "bar_width_pct": 78,
            "hurdle_badge": "Operating Leverage"
        },
        {
            "metric": "Sequential Bookings & Deal Velocity",
            "tooltip_title": "Enterprise AI agreement closures, federal/defense bookings, and sequential TCV momentum.",
            "tooltip_def": "Bookings Momentum: Q1 FY27 total bookings jumped +73% QoQ with 22 closed enterprise agreements and renewed federal defense momentum. Sustained sequential bookings growth is mandatory to validate Tom Siebel's sales reset.",
            "q_minus_1_actual": "+73% QoQ / 22 Deals",
            "q_minus_4_yoy_baseline": "Pre-Reset Pipeline",
            "street_consensus_q0e": "25+ Deals / Stable Book-to-Bill",
            "whisper_bogey_q0e": "30+ Deals + Federal Wins",
            "whisper_spread_display": "Demand Inflection",
            "bar_width_pct": 84,
            "hurdle_badge": "Pipeline Leading Ind."
        }
    ]
}

bus_2b = {
    "ticker": TICKER,
    "earnings_date": EARNINGS_DATE,
    "agent": "Pre_Guidance_Debate_Agent (Agent 2B)",
    "model": "Gemini 3.8 Flash High Standard",
    "credibility_score": 56,
    "credibility_label": "56 / 100 (75% 4Q EPS Beat Rate on Low Bar, Yet FY26 Sales Reset & -29% YoY Revenue Contraction Keep Street Skeptical)",
    "matrix_a_prior_guidance_and_track_record": [
        {
            "metric": "Q2 FY27E Revenue vs. Prior Management Guide",
            "tooltip_title": "Comparison of management's Q1 FY27 outlook for Q2 FY27 against Street consensus.",
            "tooltip_def": f"Revenue Calibration: On Sept 2, 2026, management guided Q2 FY27 revenue to $51.0M-$55.0M ($53.0M midpoint). Yahoo consensus sits at ${cons_rev:.2f}M (range $52.36M-$54.30M), effectively dead-center on guidance.",
            "prior_q_guidance_for_q0": "$51.0M - $55.0M (Q1 Call)",
            "current_street_consensus": f"${cons_rev:.2f}M (Range ${truth['street_consensus_and_targets']['yahoo_revenue_low_q0e']:.2f}M-${truth['street_consensus_and_targets']['yahoo_revenue_high_q0e']:.2f}M)",
            "historical_4q_beat_rate": "3 / 4 EPS Beats (-25.5% YoY Q1)",
            "variance_and_sandbag_commentary": "After Q3 FY26's -38.27% EPS miss and -18.53% stock drop forced a major FY27 revenue reset ($210M-$240M vs prior run-rate), management set conservative quarterly bands ($51M-$55M).",
            "credibility_grade": "Grade C+ (Rebuilding Post-Reset)"
        },
        {
            "metric": "Non-GAAP Operating Loss & $135M Cost-Cut Execution",
            "tooltip_title": "Execution on the 26% global workforce reduction and Q2 Non-GAAP operating loss band.",
            "tooltip_def": "Cost Restructuring Audit: Following the 26% workforce reduction aimed at ~$135M annualized savings, Q1 FY27 GAAP OpEx dropped -24.5% YoY to $114.24M and Reported FCF turned +$2.06M positive.",
            "prior_q_guidance_for_q0": "$(34.5)M - $(42.5)M Non-GAAP OpLoss",
            "current_street_consensus": f"-${abs(cons_eps):.2f} Non-GAAP EPS",
            "historical_4q_beat_rate": "3 / 4 Beats (+5.29% Avg Surp.)",
            "variance_and_sandbag_commentary": "Cost discipline allowed C3.ai to beat Q4 FY26 (+11.47%) and Q1 FY27 (+23.17%) EPS estimates while turning Q1 Reported FCF slightly positive ($2.06M), though $59.23M SBC masks true burn.",
            "credibility_grade": "Grade B (OpEx Cuts Delivering)"
        },
        {
            "metric": "Full-Year FY27 Outlook & Cash Runway ($651.07M)",
            "tooltip_title": "Full-year FY27 revenue ($210M-$240M) and operating loss ($(123)M-$(155)M) guidance durability.",
            "tooltip_def": "Balance Sheet & FY27 Guide: C3.ai ended Q1 FY27 with $651.07M in cash & ST investments vs $5.79M total debt ($645.28M net cash), providing multi-year runway while Siebel rebuilds enterprise sales.",
            "prior_q_guidance_for_q0": "$210M-$240M FY27 Rev / $(123)M-$(155)M Loss",
            "current_street_consensus": "FY27 Reaffirmation Required",
            "historical_4q_beat_rate": "1st Positive FCF Qtr in Q1 ($2.06M)",
            "variance_and_sandbag_commentary": "Tom Siebel's May 2026 return as CEO and $69M open-market share purchase ($11.16 avg) stabilized governance, but Wall Street demands sequential revenue acceleration above $55M.",
            "credibility_grade": "Grade C+ (Show-Me Turnaround)"
        }
    ],
    "matrix_b_forward_guidance_bogeys": [
        {
            "forward_metric": "Q3 FY27E Revenue Guide & Sequential Inflection",
            "tooltip_title": "Q3 FY27 (Jan 2027 quarter) revenue guidance showing a return to sequential top-line growth.",
            "tooltip_def": "Q3 FY27 Inflection Bogey: Reaching the $225M midpoint of FY27 guidance ($210M-$240M) requires H2 revenue averaging ~$60M/quarter after Q1's $52.38M and Q2's ~$53.2M.",
            "street_consensus_hurdle": "$55.0M-$57.5M Q3E (+4-8% QoQ)",
            "bull_case_bogey": ">= $59.0M Q3E + Raise FY27 Low End (> $220M)",
            "bear_case_breakdown": "< $53.0M Q3E or FY27 Guidance Trim (< $210M)",
            "sensitivity_badge": "Primary Re-Rating Catalyst",
            "strategic_rationale": "With 26.71% short interest and an Underperform consensus, proving Q1's +73% QoQ bookings surge converts into Q3 revenue acceleration is the #1 trigger for a short-covering rally."
        },
        {
            "forward_metric": "Free Cash Flow & SBC Normalization ($59.23M/qtr)",
            "tooltip_title": "Sustaining positive Reported FCF while curbing SBC dilution (113% of Q1 revenue).",
            "tooltip_def": "Forensic Cash & SBC Audit: Q1 FY27 Reported FCF turned +$2.06M positive aided by a +$33.37M working capital inflow and $72.81M option exercise proceeds, yet GAAP SBC of $59.23M pulled True FCF to -$57.17M.",
            "street_consensus_hurdle": "Manageable Cash Burn (< -$20M FCF)",
            "bull_case_bogey": "Positive Reported FCF + SBC < $50M/qtr",
            "bear_case_breakdown": "Return to -$40M+ OCF Burn & Rising Share Count",
            "sensitivity_badge": "Quality of Earnings",
            "strategic_rationale": "Share count rose +16.8% YoY to 159.81M; bulls need proof Q1's positive FCF was structural restructuring leverage rather than one-off working capital timing."
        },
        {
            "forward_metric": "C3 Agentic AI & Federal / Defense Contract Conversion",
            "tooltip_title": "Conversion of C3 Agentic AI pilots and federal defense wins into multi-year subscription ARR.",
            "tooltip_def": "Agentic AI & Federal Pipeline: Investors are watching enterprise deal size expansion beyond initial pilot deployments and federal agency expansions under President Stephen Ehikian and CEO Tom Siebel.",
            "street_consensus_hurdle": "25+ Deals & Stable Subscription Mix (>92%)",
            "bull_case_bogey": "Major 7/8-Figure Federal & Enterprise Expansions",
            "bear_case_breakdown": "Pilot Churn or Renewed Sales Execution Slippage",
            "sensitivity_badge": "Pipeline Credibility",
            "strategic_rationale": "At 4.53x EV/Sales (vs Palantir at 55.5x and Snowflake at 18.0x), any credible ARR inflection narrows a massive valuation discount."
        }
    ],
    "section_4b_pre_print_debates": [
        {
            "debate_id": "DEBATE_1",
            "title": "Sales Reset Inflection vs. Structural Revenue Contraction (-29.3% YoY Q2E)",
            "consensus_view": f"Sell-side bears (10 analysts, Underperform 3.54, ${mean_pt:.2f} mean PT implying {upside_to_pt:.2f}% downside) argue C3.ai's revenue reset from ~$75M/qtr to ~$52M/qtr reflects lost enterprise competitiveness against Palantir (+95.9% YoY) and hyperscale native AI stacks.",
            "variant_perception": "Contrarian bulls point to Q1 FY27's +73% QoQ bookings rebound, Tom Siebel's May 2026 return as CEO alongside a $69M insider stock purchase at $11.16/sh, and 26.71% short interest creating an asymmetric squeeze setup if Q3 guidance inflects toward $59M+.",
            "call_focus_question": "CEO Tom Siebel & President Stephen Ehikian: Following Q1's +73% sequential bookings jump and sales force overhaul, how quickly will those 22 enterprise agreements convert into recognized subscription revenue to hit the $210M-$240M FY27 target?"
        },
        {
            "debate_id": "DEBATE_2",
            "title": "Forensic FCF Turnaround (+$2.06M) vs. $59.23M SBC & Working Capital Quality",
            "consensus_view": "Forensic skeptics note that Q1 FY27's +$2.07M Operating Cash Flow relied heavily on a +$33.37M working capital tailwind (following -$54.44M OCF in Q4 FY26), while $59.23M in SBC (113% of revenue) kept True Forensic FCF at -$57.17M and diluted shares +16.8% YoY.",
            "variant_perception": "Constructive analysts highlight that GAAP OpEx already fell -24.5% YoY to $114.24M, Non-GAAP gross margin rebounded from ~22% GAAP to 50% Non-GAAP, and $651.07M cash ($645.28M net cash) removes any near-term financing or solvency overhang.",
            "call_focus_question": "CFO Hitesh Lath: How much of the $135M annualized restructuring savings has flowed through Q2 operating expenses, and what is your sustainable quarterly Free Cash Flow and SBC trajectory for H2 FY27?"
        },
        {
            "debate_id": "DEBATE_3",
            "title": "Extreme 26.71% Short Interest & 0.03 Put/Call OI Skew vs. 137% Event IV",
            "consensus_view": f"Volatility desks flag that Dec 4 ATM straddle pricing (±{opt_move_pct:.2f}% / ${opt_move_usd:.2f} at {opt_iv_pct:.1f}% IV) charges more than double C3.ai's trailing 4Q average 1-day post-earnings move (±{avg_1d_move:.2f}%), creating a steep +{vol_delta:.2f}% vol-crush hurdle for naked option buyers.",
            "variant_perception": f"Event-driven traders emphasize the stark divergence between {short_float:.2f}% short float and a 0.03 Put/Call OI ratio—retail and tactical funds are loaded with upside calls betting that any clean beat-and-reaffirm triggers forced short covering above $11.50.",
            "call_focus_question": "President Stephen Ehikian: What portion of Q2/H2 demand is driven by the C3 Agentic AI suite and federal defense awards versus legacy energy/industrial renewals, and are pilot-to-production conversion rates improving?"
        }
    ]
}

bus_2c = {
    "ticker": TICKER,
    "earnings_date": EARNINGS_DATE,
    "agent": "Pre_Whisper_Sentiment_Agent (Agent 2C)",
    "model": "Gemini 3.8 Flash High Standard",
    "verified_products": [
        "C3 Agentic AI Platform: Enterprise-scale agentic and generative AI orchestration platform across supply chain, defense, and asset reliability",
        "C3 AI Applications (Defense, Energy, Manufacturing): Pre-built vertical SaaS applications for predictive maintenance, grid optimization, and intelligence",
        "Prioritized Engineering Services (PES): High-margin customer co-engineering and model deployment services bundled with subscription tiers",
        "C3 Generative AI & Federal Suite: FedRAMP-aligned enterprise search and agentic workflow tools targeting US DoD and civilian agencies"
    ],
    "four_pillar_sentiment": {
        "options_volatility_score": 48,
        "options_volatility_desc": f"48/100 (Dec 4 ATM Straddle implies ±{opt_move_pct:.2f}% / ${opt_move_usd:.2f} at {opt_iv_pct:.1f}% IV vs {avg_1d_move:.2f}% 4Q Avg Realized Move — +{vol_delta:.2f}% Event Vol Overpricing; Heavy Call Skew at {put_call_ratio:.2f} P/C OI)",
        "institutional_positioning_score": 28,
        "institutional_positioning_desc": f"28/100 ({analyst_cnt} Analysts rate Underperform 3.54 with ${mean_pt:.2f} Mean PT implying {upside_to_pt:.2f}% downside; High PT ${high_pt:.0f}, Low ${low_pt:.0f} amid -29% YoY revenue contraction)",
        "retail_sentiment_score": 58,
        "retail_sentiment_desc": "58/100 (Speculative FinTwit & Stocktwits squeeze interest anchored to Tom Siebel's $69M insider buy and $10 technical floor, offset by WSB skepticism over revenue shrink)",
        "short_interest_score": 88,
        "short_interest_desc": f"88/100 (Elevated {short_float:.2f}% Short Interest of Float — crowded institutional short positioning creating acute squeeze asymmetry on any Q3 guidance inflection)"
    },
    "retail_vs_institutional_audit": {
        "retail_narrative": f"Across Reddit (r/wallstreetbets), FinTwit, and Stocktwits, C3.ai at ${spot_price:.2f} elicits a sharp split between skeptical 'legacy AI wrapper' bears and tactical squeeze hunters. Bulls point to founder Tom Siebel returning as CEO with a $69M personal share buy at $11.16, {short_float:.2f}% short float, and a 0.03 Put/Call OI ratio, while skeptics avoid paying {opt_iv_pct:.1f}% IV for a software name shrinking ~29% YoY.",
        "institutional_narrative": f"Wall Street institutions remain broadly underweight ({analyst_cnt} analysts, Underperform consensus, ${mean_pt:.2f} mean PT), treating Q2 FY27 as a 'show-me' turnaround print. Desks acknowledge that 26% headcount cuts and $651.07M cash eliminate liquidity risk, yet institutional longs require concrete Q3 revenue acceleration above $57M-$59M and lower SBC before re-rating AI above 4.5x EV/Sales."
    }
}

(BUS_DIR / f"{TICKER}_{EARNINGS_DATE}_pre_agent2a_kpis.json").write_text(json.dumps(bus_2a, indent=2), encoding="utf-8")
(BUS_DIR / f"{TICKER}_{EARNINGS_DATE}_pre_agent2b_guidance.json").write_text(json.dumps(bus_2b, indent=2), encoding="utf-8")
(BUS_DIR / f"{TICKER}_{EARNINGS_DATE}_pre_agent2c_sentiment.json").write_text(json.dumps(bus_2c, indent=2), encoding="utf-8")
print(f"[SUCCESS] Wrote Layer 2 pre_agent_bus files for {TICKER} ({EARNINGS_DATE}).")
