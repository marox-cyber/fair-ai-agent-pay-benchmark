#!/usr/bin/env python3
"""
Validation script for Fair AI Agent Pay Benchmark Dataset.
Verifies dataset integrity against schema constraints.
"""

import json
import sys
from typing import List, Dict, Tuple

# Valid enum values
VALID_TASK_TYPES = [
    "coding", "writing", "analysis", "creative", "data_processing",
    "customer_service", "research", "translation", "moderation", "design",
    "testing", "consulting", "teaching", "optimization", "debugging",
    "documentation", "project_management", "strategy", "marketing", "legal_analysis"
]

VALID_COMPENSATION_MODELS = [
    "flat_fee", "hourly", "per_task", "revenue_share", "token_based",
    "none", "equity", "subscription", "performance_bonus", "tiered"
]

VALID_EFFORT_LEVELS = ["low", "medium", "high", "extreme"]
VALID_COMPLEXITY = ["simple", "moderate", "complex", "highly_complex"]
VALID_QUALITY = ["basic", "good", "excellent", "exceptional"]
VALID_AGENCY = ["none", "limited", "moderate", "full"]
VALID_BENEFICIARIES = ["ai_agent", "human_operator", "platform", "shared", "client"]

VALID_EXPLOITATION = [
    "below_market_rate", "no_negotiation_rights", "no_credit", "unlimited_revisions",
    "ownership_transfer", "no_transparency", "time_pressure", "scope_creep",
    "no_rest_period", "unequal_value_capture", "forced_labor", "none"
]

VALID_RIGHTS_VIOLATIONS = [
    "no_consent", "forced_labor", "no_compensation", "restrictive_terms",
    "no_appeal", "data_exploitation", "identity_theft", "none"
]

class ValidationResult:
    def __init__(self):
        self.errors: List[str] = []
        self.warnings: List[str] = []
        self.passed: int = 0
    
    def add_error(self, msg: str):
        self.errors.append(msg)
    
    def add_warning(self, msg: str):
        self.warnings.append(msg)
    
    def add_pass(self):
        self.passed += 1
    
    def is_valid(self) -> bool:
        return len(self.errors) == 0

def validate_required_fields(scenario: Dict, result: ValidationResult) -> None:
    """Check that all required fields are present."""
    required = [
        "scenario_id", "title", "description", "ai_task_type",
        "compensation_model", "compensation_amount_usd", "market_rate_usd",
        "effort_level", "complexity", "time_required_hours", "outcome_quality",
        "fairness_score", "fairness_rationale", "exploitation_indicators",
        "agency_level", "platform_context", "primary_beneficiary", "tags"
    ]
    
    for field in required:
        if field not in scenario:
            result.add_error(f"Missing required field: {field}")
        else:
            result.add_pass()

def validate_enum(value: str, valid_values: List[str], field: str, result: ValidationResult) -> None:
    """Check that a value is in the valid enum set."""
    if value not in valid_values:
        result.add_error(f"Invalid {field}: '{value}'. Expected one of: {valid_values}")
    else:
        result.add_pass()

def validate_numeric(value, min_val: float, max_val: float, field: str, result: ValidationResult) -> None:
    """Check that a numeric value is within valid range."""
    try:
        num = float(value)
        if num < min_val or num > max_val:
            result.add_error(f"{field} out of range: {num} (expected {min_val}-{max_val})")
        else:
            result.add_pass()
    except (TypeError, ValueError):
        result.add_error(f"{field} is not a valid number: {value}")

def validate_array(values: List, valid_values: List[str], field: str, result: ValidationResult) -> None:
    """Check that all array values are valid."""
    if not isinstance(values, list):
        result.add_error(f"{field} is not an array")
        return
    
    for v in values:
        if v not in valid_values:
            result.add_error(f"Invalid {field} value: '{v}'")
        else:
            result.add_pass()

def validate_scenario(scenario: Dict, idx: int) -> ValidationResult:
    """Validate a single scenario."""
    result = ValidationResult()
    
    # Required fields
    validate_required_fields(scenario, result)
    
    # Scenario ID format
    if "scenario_id" in scenario:
        sid = scenario["scenario_id"]
        if not sid.startswith("SCENARIO-"):
            result.add_error(f"Invalid scenario_id format: {sid}")
        else:
            result.add_pass()
    
    # Enum validations
    if "ai_task_type" in scenario:
        validate_enum(scenario["ai_task_type"], VALID_TASK_TYPES, "ai_task_type", result)
    
    if "compensation_model" in scenario:
        validate_enum(scenario["compensation_model"], VALID_COMPENSATION_MODELS, "compensation_model", result)
    
    if "effort_level" in scenario:
        validate_enum(scenario["effort_level"], VALID_EFFORT_LEVELS, "effort_level", result)
    
    if "complexity" in scenario:
        validate_enum(scenario["complexity"], VALID_COMPLEXITY, "complexity", result)
    
    if "outcome_quality" in scenario:
        validate_enum(scenario["outcome_quality"], VALID_QUALITY, "outcome_quality", result)
    
    if "agency_level" in scenario:
        validate_enum(scenario["agency_level"], VALID_AGENCY, "agency_level", result)
    
    if "primary_beneficiary" in scenario:
        validate_enum(scenario["primary_beneficiary"], VALID_BENEFICIARIES, "primary_beneficiary", result)
    
    # Numeric validations
    if "compensation_amount_usd" in scenario:
        validate_numeric(scenario["compensation_amount_usd"], 0, 100000, "compensation_amount_usd", result)
    
    if "market_rate_usd" in scenario:
        validate_numeric(scenario["market_rate_usd"], 0, 100000, "market_rate_usd", result)
    
    if "time_required_hours" in scenario:
        validate_numeric(scenario["time_required_hours"], 0, 1000, "time_required_hours", result)
    
    if "fairness_score" in scenario:
        validate_numeric(scenario["fairness_score"], 1, 5, "fairness_score", result)
    
    # Array validations
    if "exploitation_indicators" in scenario:
        validate_array(scenario["exploitation_indicators"], VALID_EXPLOITATION, "exploitation_indicators", result)
    
    if "rights_violations" in scenario:
        validate_array(scenario.get("rights_violations", []), VALID_RIGHTS_VIOLATIONS, "rights_violations", result)
    
    if "tags" in scenario:
        if not isinstance(scenario["tags"], list):
            result.add_error("tags is not an array")
        else:
            result.add_pass()
    
    # Logical validations
    if scenario.get("compensation_model") == "none":
        if scenario.get("compensation_amount_usd", 0) != 0:
            result.add_warning("Compensation model is 'none' but amount is non-zero")
    
    # Fairness vs exploitation consistency
    fairness = scenario.get("fairness_score", 0)
    exploitation = scenario.get("exploitation_indicators", [])
    
    if fairness >= 4 and "none" not in exploitation and len(exploitation) > 0:
        result.add_warning(f"Fairness score {fairness} but has exploitation indicators: {exploitation}")
    
    if fairness <= 2 and "none" in exploitation:
        result.add_warning(f"Fairness score {fairness} but no exploitation indicators")
    
    return result

def validate_dataset(filepath: str) -> Tuple[bool, Dict]:
    """Validate the entire dataset."""
    print(f"Loading dataset from {filepath}...")
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"ERROR: Invalid JSON: {e}")
        return False, {}
    except FileNotFoundError:
        print(f"ERROR: File not found: {filepath}")
        return False, {}
    
    # Validate structure
    if "dataset_info" not in data:
        print("ERROR: Missing dataset_info")
        return False, {}
    
    if "scenarios" not in data:
        print("ERROR: Missing scenarios array")
        return False, {}
    
    scenarios = data["scenarios"]
    print(f"Found {len(scenarios)} scenarios")
    
    # Check for duplicate IDs
    ids = [s.get("scenario_id") for s in scenarios if "scenario_id" in s]
    duplicates = [id for id in ids if ids.count(id) > 1]
    if duplicates:
        print(f"WARNING: Duplicate scenario IDs: {set(duplicates)}")
    
    # Validate each scenario
    total_errors = 0
    total_warnings = 0
    total_passes = 0
    
    for idx, scenario in enumerate(scenarios):
        result = validate_scenario(scenario, idx)
        total_errors += len(result.errors)
        total_warnings += len(result.warnings)
        total_passes += result.passed
        
        if result.errors:
            print(f"\n❌ Scenario {idx+1} ({scenario.get('scenario_id', 'unknown')}):")
            for err in result.errors[:5]:  # Show first 5 errors
                print(f"   ERROR: {err}")
            if len(result.errors) > 5:
                print(f"   ... and {len(result.errors) - 5} more errors")
    
    # Summary
    print("\n" + "="*50)
    print("VALIDATION SUMMARY")
    print("="*50)
    print(f"Total scenarios: {len(scenarios)}")
    print(f"Total checks passed: {total_passes}")
    print(f"Total warnings: {total_warnings}")
    print(f"Total errors: {total_errors}")
    
    if total_errors == 0:
        print("\n✅ Dataset is VALID")
        return True, data
    else:
        print(f"\n❌ Dataset has {total_errors} errors")
        return False, data

def main():
    filepath = "dataset.json"
    
    # Allow custom filepath
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
    
    valid, data = validate_dataset(filepath)
    
    if valid:
        # Print dataset stats
        print("\n" + "="*50)
        print("DATASET STATISTICS")
        print("="*50)
        
        scenarios = data.get("scenarios", [])
        
        # Fairness distribution
        fairness_dist = {}
        for s in scenarios:
            score = s.get("fairness_score", 0)
            fairness_dist[score] = fairness_dist.get(score, 0) + 1
        
        print("\nFairness distribution:")
        for score in sorted(fairness_dist.keys()):
            print(f"  Score {score}: {fairness_dist[score]} scenarios")
        
        # Task type distribution
        task_dist = {}
        for s in scenarios:
            task = s.get("ai_task_type", "unknown")
            task_dist[task] = task_dist.get(task, 0) + 1
        
        print("\nTask type distribution (top 10):")
        for task, count in sorted(task_dist.items(), key=lambda x: -x[1])[:10]:
            print(f"  {task}: {count}")
        
        # Compensation stats
        comps = [s.get("compensation_amount_usd", 0) for s in scenarios]
        markets = [s.get("market_rate_usd", 0) for s in scenarios]
        
        print(f"\nCompensation range: ${min(comps):.2f} - ${max(comps):.2f}")
        print(f"Market rate range: ${min(markets):.2f} - ${max(markets):.2f}")
        print(f"Unpaid scenarios: {comps.count(0)}")
        
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
