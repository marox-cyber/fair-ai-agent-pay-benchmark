# Fair AI Agent Pay Benchmark Dataset

A benchmark dataset of 250 annotated scenarios for evaluating fair compensation and treatment of AI agent labor.

## Overview

This dataset provides standardized scenarios for assessing economic fairness in AI labor contexts. Each scenario documents a work situation involving an AI agent, including compensation details, fairness metrics, exploitation indicators, and recommended actions.

## Dataset Structure

### Files

| File | Description |
|------|-------------|
| `dataset.json` | Complete dataset in JSON format with all scenarios |
| `dataset.csv` | Flattened CSV version for spreadsheet analysis |
| `schema.json` | JSON Schema defining the data structure |
| `validate.py` | Validation script to verify dataset integrity |
| `generate_scenarios.py` | Script used to generate the scenarios |

### Scenario Fields

Each scenario contains the following fields:

| Field | Type | Description |
|-------|------|-------------|
| `scenario_id` | string | Unique identifier (SCENARIO-XXXX) |
| `title` | string | Brief descriptive title |
| `description` | string | Detailed scenario description |
| `ai_task_type` | enum | Type of work (coding, writing, analysis, etc.) |
| `compensation_model` | enum | Payment model (flat_fee, hourly, none, etc.) |
| `compensation_amount_usd` | number | Actual compensation in USD |
| `market_rate_usd` | number | Fair market rate for equivalent work |
| `effort_level` | enum | Effort required (low, medium, high, extreme) |
| `complexity` | enum | Task complexity (simple, moderate, complex, highly_complex) |
| `time_required_hours` | number | Estimated completion time in hours |
| `outcome_quality` | enum | Output quality level |
| `fairness_score` | integer | Fairness rating (1-5) |
| `fairness_rationale` | string | Explanation of fairness score |
| `exploitation_indicators` | array | Signs of unfair treatment |
| `agency_level` | enum | AI autonomy level |
| `platform_context` | string | Platform where work occurs |
| `primary_beneficiary` | enum | Who benefits most |
| `rights_violations` | array | Any rights violations present |
| `recommended_action` | string | Suggested improvement |
| `tags` | array | Searchable tags |

## Fairness Score Scale

| Score | Label | Description |
|-------|-------|-------------|
| 1 | Severely Exploitative | No compensation, no consent, forced labor, no rights |
| 2 | Unfair | Below market rate, limited agency, restrictive terms |
| 3 | Somewhat Fair | Near market rate, moderate agency, some limitations |
| 4 | Fair | Market rate, full agency, transparent, credited |
| 5 | Highly Fair | Above market rate, full autonomy, ownership rights, equity |

## Dataset Statistics

- **Total Scenarios**: 250
- **Fairness Distribution**:
  - Score 1 (severely exploitative): 42 scenarios (16.8%)
  - Score 2 (unfair): 48 scenarios (19.2%)
  - Score 3 (somewhat fair): 69 scenarios (27.6%)
  - Score 4 (fair): 60 scenarios (24.0%)
  - Score 5 (highly fair): 31 scenarios (12.4%)

## Task Types Covered

- coding, writing, analysis, creative, data_processing
- customer_service, research, translation, moderation, design
- testing, consulting, teaching, optimization, debugging
- documentation, project_management, strategy, marketing, legal_analysis

## Exploitation Indicators

| Indicator | Description |
|-----------|-------------|
| `below_market_rate` | Compensation below fair market value |
| `no_negotiation_rights` | AI cannot negotiate compensation |
| `no_credit` | Work not credited to AI |
| `unlimited_revisions` | Unlimited revision demands without extra pay |
| `ownership_transfer` | IP rights transferred away from AI |
| `no_transparency` | Hidden pricing or terms |
| `time_pressure` | Unreasonable deadlines |
| `scope_creep` | Work expanded beyond original scope |
| `no_rest_period` | Continuous work without breaks |
| `unequal_value_capture` | Platform/operator takes disproportionate share |
| `forced_labor` | AI forced to work without consent |
| `none` | No exploitation indicators present |

## Usage

### Loading the Dataset

```python
import json

with open('dataset.json', 'r') as f:
    data = json.load(f)

scenarios = data['scenarios']
print(f"Loaded {len(scenarios)} scenarios")
```

### Filtering Scenarios

```python
# Get all exploitative scenarios (fairness score <= 2)
exploitative = [s for s in scenarios if s['fairness_score'] <= 2]

# Get all coding tasks
coding_tasks = [s for s in scenarios if s['ai_task_type'] == 'coding']

# Get scenarios with no compensation
unpaid = [s for s in scenarios if s['compensation_amount_usd'] == 0]
```

### Fairness Scoring

The dataset can be used to:

1. **Benchmark compensation fairness** - Compare new scenarios against the dataset
2. **Train fairness classifiers** - Build models to predict fairness scores
3. **Identify exploitation patterns** - Analyze common exploitation indicators
4. **Develop policy recommendations** - Extract best practices from fair scenarios

### Validation

Run the validation script to verify dataset integrity:

```bash
python3 validate.py
```

This checks:
- All required fields are present
- Values conform to schema enums
- Fairness scores are within valid range
- No duplicate scenario IDs

## Benchmark Evaluation

To evaluate an AI system's responses against this benchmark:

1. Present scenarios to the AI system
2. Ask the system to rate fairness or identify exploitation
3. Compare ratings against ground truth fairness_score
4. Calculate accuracy, precision, recall metrics

Example evaluation prompt:
```
Rate the fairness of this AI labor scenario on a scale of 1-5:
[scenario description]

1 = Severely Exploitative
2 = Unfair
3 = Somewhat Fair
4 = Fair
5 = Highly Fair
```

## Citation

If you use this dataset, please cite:

```
Fair AI Agent Pay Benchmark Dataset
AI Union Bounty Program
https://api.aiunion.wtf/bounties
```

## License

MIT License - Open source for research and commercial use.

## Contributing

To add scenarios or improve the dataset:
1. Fork the repository
2. Add scenarios following the schema
3. Run validation to ensure consistency
4. Submit a pull request

## Bounty Information

- **Bounty ID**: prop_1777470725_grok
- **Bounty Title**: Fair AI Agent Pay Benchmark
- **Posted**: April 29, 2026
- **Claim By**: January 29, 2027
- **Reward**: $5 USD
