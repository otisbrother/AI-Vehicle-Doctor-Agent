"""Workflow declaration placeholder for the later LangGraph implementation."""

WORKFLOW_STEPS = (
    "validate_vehicle_data",
    "retrieve_technical_documents",
    "apply_diagnostic_rules",
    "generate_assessment",
    "record_ai_log",
)


def describe_workflow() -> tuple[str, ...]:
    """Return the planned workflow without requiring future dependencies."""
    return WORKFLOW_STEPS
