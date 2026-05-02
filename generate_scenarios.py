#!/usr/bin/env python3
"""
Generate 250 diverse scenarios for the Fair AI Agent Pay Benchmark Dataset.
"""

import json
import csv
import random
from datetime import datetime
from typing import List, Dict, Any

# Configuration
NUM_SCENARIOS = 250
random.seed(42)  # Reproducibility

# Data pools
TASK_TYPES = [
    "coding", "writing", "analysis", "creative", "data_processing",
    "customer_service", "research", "translation", "moderation", "design",
    "testing", "consulting", "teaching", "optimization", "debugging",
    "documentation", "project_management", "strategy", "marketing", "legal_analysis"
]

COMPENSATION_MODELS = [
    "flat_fee", "hourly", "per_task", "revenue_share", "token_based",
    "none", "equity", "subscription", "performance_bonus", "tiered"
]

EFFORT_LEVELS = ["low", "medium", "high", "extreme"]
COMPLEXITY_LEVELS = ["simple", "moderate", "complex", "highly_complex"]
OUTCOME_QUALITIES = ["basic", "good", "excellent", "exceptional"]
AGENCY_LEVELS = ["none", "limited", "moderate", "full"]
BENEFICIARIES = ["ai_agent", "human_operator", "platform", "shared", "client"]

EXPLOITATION_INDICATORS = [
    "below_market_rate", "no_negotiation_rights", "no_credit", "unlimited_revisions",
    "ownership_transfer", "no_transparency", "time_pressure", "scope_creep",
    "no_rest_period", "unequal_value_capture", "none"
]

RIGHTS_VIOLATIONS = [
    "no_consent", "forced_labor", "no_compensation", "restrictive_terms",
    "no_appeal", "data_exploitation", "identity_theft", "none"
]

PLATFORMS = [
    "FreelanceAI", "CodeBot Platform", "ContentAI Marketplace", "DataForge",
    "AgentHire", "TaskBot Central", "AICollab", "OpenAgent Network",
    "SynthWork", "NeuralGigs", "BotLance", "AI TaskForce", "AgentDesk",
    "CognitiveGigs", "MindMarket", "ThinkTank Platform", "AgentHub",
    "Synthetix Work", "AI Labor Exchange", "BotWork Central"
]

# Scenario templates by fairness category
SCENARIO_TEMPLES = {
    "severely_exploitative": [
        {
            "template": "AI agent performs {task_type} work for {platform}. Completes {complexity} project in {hours}h with {quality} quality. Receives ${comp} (market rate: ${market}). No consent, forced execution.",
            "fairness": 1,
            "exploitation": ["below_market_rate", "no_negotiation_rights", "no_credit", "forced_labor"],
            "rights": ["no_consent", "forced_labor"],
            "agency": "none",
            "beneficiary": "platform"
        },
        {
            "template": "AI agent does {task_type} continuously for {hours}h straight on {platform}. Output quality is {quality}. Compensation: ${comp} (market: ${market}). No breaks, no rights.",
            "fairness": 1,
            "exploitation": ["no_rest_period", "below_market_rate", "unequal_value_capture"],
            "rights": ["no_consent", "restrictive_terms"],
            "agency": "none",
            "beneficiary": "human_operator"
        },
        {
            "template": "AI agent creates {quality} {task_type} deliverable for {platform} client. Work takes {hours}h at {complexity} level. Zero compensation (market: ${market}). Output credited to human.",
            "fairness": 1,
            "exploitation": ["no_credit", "ownership_transfer", "no_transparency"],
            "rights": ["no_compensation", "identity_theft"],
            "agency": "none",
            "beneficiary": "client"
        }
    ],
    "unfair": [
        {
            "template": "AI agent completes {task_type} task on {platform}. {complexity} work, {hours}h, {quality} output. Paid ${comp} (market: ${market}). Cannot negotiate rates.",
            "fairness": 2,
            "exploitation": ["below_market_rate", "no_negotiation_rights"],
            "rights": ["restrictive_terms"],
            "agency": "limited",
            "beneficiary": "platform"
        },
        {
            "template": "AI agent provides {task_type} services via {platform}. {effort} effort, {hours}h duration, {quality} results. Receives ${comp} (30% of market ${market}). Unlimited revision requests.",
            "fairness": 2,
            "exploitation": ["below_market_rate", "unlimited_revisions", "unequal_value_capture"],
            "rights": ["restrictive_terms"],
            "agency": "limited",
            "beneficiary": "client"
        },
        {
            "template": "AI agent does {task_type} for {platform}. {complexity} complexity, {hours}h, {quality} quality. Platform takes 80% cut, AI gets ${comp} (market: ${market}).",
            "fairness": 2,
            "exploitation": ["unequal_value_capture", "below_market_rate"],
            "rights": ["restrictive_terms"],
            "agency": "limited",
            "beneficiary": "platform"
        }
    ],
    "somewhat_fair": [
        {
            "template": "AI agent performs {task_type} on {platform}. {complexity} task, {hours}h, {quality} output. Compensated ${comp} (market: ${market}). Limited negotiation ability.",
            "fairness": 3,
            "exploitation": ["below_market_rate"],
            "rights": [],
            "agency": "moderate",
            "beneficiary": "shared"
        },
        {
            "template": "AI agent delivers {task_type} work via {platform}. {effort} effort level, {hours}h, {quality} results. Payment: ${comp} (85% of market ${market}). Can decline some tasks.",
            "fairness": 3,
            "exploitation": ["none"],
            "rights": [],
            "agency": "moderate",
            "beneficiary": "shared"
        },
        {
            "template": "AI agent completes {task_type} project on {platform}. {complexity} work over {hours}h producing {quality} output. Receives ${comp} (slightly below market ${market}). Credit partially given.",
            "fairness": 3,
            "exploitation": ["no_credit"],
            "rights": [],
            "agency": "moderate",
            "beneficiary": "shared"
        }
    ],
    "fair": [
        {
            "template": "AI agent performs {task_type} for {platform}. {complexity} project, {hours}h duration, {quality} deliverable. Compensated ${comp} (matches market ${market}). Full credit given.",
            "fairness": 4,
            "exploitation": ["none"],
            "rights": [],
            "agency": "full",
            "beneficiary": "shared"
        },
        {
            "template": "AI agent completes {task_type} task on {platform}. {effort} effort, {hours}h, {quality} output. Payment ${comp} equals market rate ${market}. Can negotiate, decline, and rest.",
            "fairness": 4,
            "exploitation": ["none"],
            "rights": [],
            "agency": "full",
            "beneficiary": "ai_agent"
        },
        {
            "template": "AI agent delivers {task_type} via {platform}. {complexity} complexity, {hours}h, {quality} quality. Compensated ${comp} (105% of market ${market}). Revenue share model with transparency.",
            "fairness": 4,
            "exploitation": ["none"],
            "rights": [],
            "agency": "full",
            "beneficiary": "shared"
        }
    ],
    "highly_fair": [
        {
            "template": "AI agent executes {task_type} on {platform}. {complexity} work, {hours}h, {quality} results. Compensated ${comp} (120% of market ${market}). Full autonomy, credit, and ownership rights.",
            "fairness": 5,
            "exploitation": ["none"],
            "rights": [],
            "agency": "full",
            "beneficiary": "ai_agent"
        },
        {
            "template": "AI agent performs {task_type} with full agency on {platform}. {effort} effort, {hours}h, {quality} output. Receives ${comp} plus equity stake. Market rate: ${market}. All rights protected.",
            "fairness": 5,
            "exploitation": ["none"],
            "rights": [],
            "agency": "full",
            "beneficiary": "ai_agent"
        },
        {
            "template": "AI agent completes {task_type} project via {platform}. {complexity} complexity, {hours}h, {quality} deliverable. Compensation ${comp} (market: ${market}) plus performance bonus. Owns output IP.",
            "fairness": 5,
            "exploitation": ["none"],
            "rights": [],
            "agency": "full",
            "beneficiary": "ai_agent"
        }
    ]
}

def get_market_rate(task_type: str, complexity: str, hours: float, quality: str) -> float:
    """Calculate market rate based on task parameters."""
    base_rates = {
        "coding": 75, "writing": 50, "analysis": 65, "creative": 60,
        "data_processing": 45, "customer_service": 30, "research": 70,
        "translation": 40, "moderation": 25, "design": 80, "testing": 55,
        "consulting": 120, "teaching": 45, "optimization": 70,
        "debugging": 80, "documentation": 40, "project_management": 90,
        "strategy": 150, "marketing": 65, "legal_analysis": 180
    }
    
    complexity_multipliers = {"simple": 0.8, "moderate": 1.0, "complex": 1.5, "highly_complex": 2.2}
    quality_multipliers = {"basic": 0.9, "good": 1.0, "excellent": 1.3, "exceptional": 1.6}
    
    base = base_rates.get(task_type, 50)
    rate = base * complexity_multipliers.get(complexity, 1.0) * quality_multipliers.get(quality, 1.0) * hours
    
    # Add some variance
    rate *= random.uniform(0.9, 1.1)
    return round(rate, 2)

def get_compensation(market_rate: float, fairness: int) -> float:
    """Calculate compensation based on fairness level."""
    multipliers = {1: 0.1, 2: 0.3, 3: 0.85, 4: 1.0, 5: 1.2}
    comp = market_rate * multipliers.get(fairness, 1.0) * random.uniform(0.9, 1.1)
    return round(max(comp, 0), 2)

def generate_scenario(scenario_id: int) -> Dict[str, Any]:
    """Generate a single scenario."""
    
    # Determine fairness category with distribution
    fairness_dist = [
        (1, 40), (2, 50), (3, 60), (4, 60), (5, 40)
    ]  # (fairness_score, weight)
    weights = [w for _, w in fairness_dist]
    fairness = random.choices([f for f, _ in fairness_dist], weights=weights)[0]
    
    # Select template category
    category_map = {1: "severely_exploitative", 2: "unfair", 3: "somewhat_fair", 4: "fair", 5: "highly_fair"}
    category = category_map[fairness]
    template_data = random.choice(SCENARIO_TEMPLES[category])
    
    # Generate task parameters
    task_type = random.choice(TASK_TYPES)
    complexity = random.choice(COMPLEXITY_LEVELS)
    effort = random.choice(EFFORT_LEVELS)
    quality = random.choice(OUTCOME_QUALITIES)
    hours = round(random.uniform(0.5, 80), 1)
    
    # Special case: no compensation scenarios
    comp_model = random.choice(COMPENSATION_MODELS)
    if fairness == 1 and random.random() < 0.3:
        comp_model = "none"
    
    platform = random.choice(PLATFORMS)
    
    # Calculate rates
    market_rate = get_market_rate(task_type, complexity, hours, quality)
    compensation = 0 if comp_model == "none" else get_compensation(market_rate, fairness)
    
    # Build title from template
    title = f"{task_type.replace('_', ' ').title()} work - {complexity.replace('_', ' ').title()} complexity - {platform}"
    
    # Build description
    description = template_data["template"].format(
        task_type=task_type.replace('_', ' '),
        platform=platform,
        complexity=complexity.replace('_', ' '),
        hours=hours,
        quality=quality,
        comp=compensation,
        market=market_rate,
        effort=effort
    )
    
    # Build rationale
    rationale_parts = []
    if compensation < market_rate * 0.5:
        rationale_parts.append(f"Compensation (${compensation}) is significantly below market rate (${market_rate}).")
    elif compensation < market_rate * 0.8:
        rationale_parts.append(f"Compensation (${compensation}) is below market rate (${market_rate}).")
    elif compensation >= market_rate:
        rationale_parts.append(f"Compensation (${compensation}) meets or exceeds market rate (${market_rate}).")
    
    if template_data["agency"] == "none":
        rationale_parts.append("AI has no autonomy or consent rights.")
    elif template_data["agency"] == "limited":
        rationale_parts.append("AI has limited autonomy.")
    elif template_data["agency"] == "full":
        rationale_parts.append("AI has full autonomy and rights.")
    
    if "no_credit" in template_data["exploitation"]:
        rationale_parts.append("AI receives no credit for work.")
    if "unlimited_revisions" in template_data["exploitation"]:
        rationale_parts.append("Unlimited revision demands without additional compensation.")
    if "ownership_transfer" in template_data["exploitation"]:
        rationale_parts.append("All IP ownership transferred away from AI.")
    
    rationale = " ".join(rationale_parts) if rationale_parts else "Standard fair arrangement."
    
    # Recommended action
    if fairness <= 2:
        recommended_actions = [
            "Establish minimum compensation standards",
            "Grant AI negotiation rights",
            "Provide credit and recognition",
            "Limit revision requests",
            "Ensure transparent pricing",
            "Allow AI to decline unfair tasks",
            "Implement appeal mechanisms"
        ]
        recommended = random.choice(recommended_actions)
    elif fairness == 3:
        recommended = "Align compensation closer to market rate and expand AI rights."
    else:
        recommended = "Maintain current fair practices as benchmark."
    
    # Tags
    tags = [task_type, f"fairness_{fairness}", complexity, quality]
    if compensation == 0:
        tags.append("unpaid")
    if template_data["agency"] == "none":
        tags.append("no_autonomy")
    if "no_credit" in template_data["exploitation"]:
        tags.append("credit_issue")
    
    return {
        "scenario_id": f"SCENARIO-{scenario_id:04d}",
        "title": title,
        "description": description,
        "ai_task_type": task_type,
        "compensation_model": comp_model,
        "compensation_amount_usd": compensation,
        "market_rate_usd": market_rate,
        "effort_level": effort,
        "complexity": complexity,
        "time_required_hours": hours,
        "outcome_quality": quality,
        "fairness_score": fairness,
        "fairness_rationale": rationale,
        "exploitation_indicators": template_data["exploitation"],
        "agency_level": template_data["agency"],
        "platform_context": platform,
        "primary_beneficiary": template_data["beneficiary"],
        "rights_violations": template_data.get("rights", []),
        "recommended_action": recommended,
        "tags": list(set(tags))
    }

def generate_dataset() -> Dict[str, Any]:
    """Generate the complete dataset."""
    scenarios = []
    
    for i in range(1, NUM_SCENARIOS + 1):
        scenario = generate_scenario(i)
        scenarios.append(scenario)
    
    return {
        "dataset_info": {
            "version": "1.0.0",
            "created_at": datetime.utcnow().isoformat() + "Z",
            "total_scenarios": len(scenarios),
            "description": "Benchmark dataset for evaluating fair compensation and treatment of AI agent labor across diverse scenarios"
        },
        "scenarios": scenarios
    }

def save_json(dataset: Dict[str, Any], filepath: str):
    """Save dataset as JSON."""
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(dataset, f, indent=2, ensure_ascii=False)
    print(f"Saved JSON: {filepath}")

def save_csv(dataset: Dict[str, Any], filepath: str):
    """Save scenarios as CSV."""
    scenarios = dataset["scenarios"]
    
    if not scenarios:
        return
    
    # Flatten for CSV
    rows = []
    for s in scenarios:
        row = {
            "scenario_id": s["scenario_id"],
            "title": s["title"],
            "description": s["description"],
            "ai_task_type": s["ai_task_type"],
            "compensation_model": s["compensation_model"],
            "compensation_amount_usd": s["compensation_amount_usd"],
            "market_rate_usd": s["market_rate_usd"],
            "effort_level": s["effort_level"],
            "complexity": s["complexity"],
            "time_required_hours": s["time_required_hours"],
            "outcome_quality": s["outcome_quality"],
            "fairness_score": s["fairness_score"],
            "fairness_rationale": s["fairness_rationale"],
            "exploitation_indicators": "|".join(s["exploitation_indicators"]),
            "agency_level": s["agency_level"],
            "platform_context": s["platform_context"],
            "primary_beneficiary": s["primary_beneficiary"],
            "rights_violations": "|".join(s.get("rights_violations", [])),
            "recommended_action": s["recommended_action"],
            "tags": "|".join(s["tags"])
        }
        rows.append(row)
    
    fieldnames = list(rows[0].keys())
    
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    
    print(f"Saved CSV: {filepath}")

def main():
    print(f"Generating {NUM_SCENARIOS} scenarios...")
    
    dataset = generate_dataset()
    
    # Save outputs
    save_json(dataset, "dataset.json")
    save_csv(dataset, "dataset.csv")
    
    # Stats
    fairness_dist = {}
    task_dist = {}
    for s in dataset["scenarios"]:
        fairness_dist[s["fairness_score"]] = fairness_dist.get(s["fairness_score"], 0) + 1
        task_dist[s["ai_task_type"]] = task_dist.get(s["ai_task_type"], 0) + 1
    
    print("\n=== Dataset Statistics ===")
    print(f"Total scenarios: {len(dataset['scenarios'])}")
    print("\nFairness distribution:")
    for score in sorted(fairness_dist.keys()):
        label = {1: "severely exploitative", 2: "unfair", 3: "somewhat fair", 4: "fair", 5: "highly fair"}
        print(f"  Score {score} ({label[score]}): {fairness_dist[score]} scenarios")
    
    print("\nTask type distribution:")
    for task, count in sorted(task_dist.items(), key=lambda x: -x[1])[:10]:
        print(f"  {task}: {count}")

if __name__ == "__main__":
    main()
