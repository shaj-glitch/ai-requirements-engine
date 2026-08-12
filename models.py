from pydantic import BaseModel, Field


class TechnicalSpecification(BaseModel):
    api: list[str] = Field(default_factory=list)
    data_model: list[str] = Field(default_factory=list)
    validation: list[str] = Field(default_factory=list)
    security: list[str] = Field(default_factory=list)
    error_handling: list[str] = Field(default_factory=list)
    integration: list[str] = Field(default_factory=list)
    audit_logging: list[str] = Field(default_factory=list)


class UserStory(BaseModel):
    id: str
    title: str
    story: str
    acceptance_criteria: list[str]
    business_rules: list[str] = Field(default_factory=list)
    dependencies: list[str] = Field(default_factory=list)
    priority: str = "Should"
    estimate: str = "TBD"
    technical_specification: TechnicalSpecification


class Feature(BaseModel):
    id: str
    name: str
    description: str
    user_stories: list[UserStory]


class Epic(BaseModel):
    id: str
    name: str
    description: str
    features: list[Feature]


class TestScenario(BaseModel):
    id: str
    title: str
    type: str
    preconditions: str
    steps: list[str]
    expected_result: str


class TraceabilityItem(BaseModel):
    source_requirement: str
    target_ids: list[str]


class RequirementsAnalysis(BaseModel):
    summary: str
    stakeholders: list[str]
    functional_requirements: list[str]
    non_functional_requirements: list[str]
    business_rules: list[str]
    assumptions: list[str]
    open_questions: list[str]
    epics: list[Epic]
    test_scenarios: list[TestScenario]
    traceability: list[TraceabilityItem]
