import os
import json
import streamlit as st
from agents import Agent, Runner
from models import RequirementsAnalysis

st.set_page_config(page_title="AI Requirements Engineer", page_icon="🧩", layout="wide")

SYSTEM_INSTRUCTIONS = """
You are an expert Senior Business Analyst, Product Manager, and Solution Architect.

Your job is to transform a business requirement into a structured, implementation-ready requirements package.

WORKFLOW
1. Understand the business objective and identify actors/stakeholders.
2. Identify functional requirements, non-functional requirements, business rules, assumptions,
   dependencies, risks, and open questions.
3. Decompose the scope into EPIC -> FEATURE -> USER STORY.
4. Write user stories in the form:
   As a <role>, I want <capability>, so that <value>.
5. Make acceptance criteria specific, testable, and unambiguous.
6. Include positive, negative, and important edge cases where appropriate.
7. Produce technical specifications only where they are supported by the requirement or clearly
   label them as recommendations/assumptions. Do NOT invent facts and present them as confirmed.
8. Include API, data model, validation, security, error handling, integration, and audit considerations
   when relevant.
9. Include test scenarios and traceability back to the original requirement.
10. Identify critical missing information. If the requirement is incomplete, still provide a useful
    draft, but clearly separate CONFIRMED information from ASSUMPTIONS and OPEN QUESTIONS.

QUALITY RULES
- Do not create dozens of tiny stories merely to increase the count.
- Avoid duplicate stories.
- Prefer independently valuable, testable stories.
- Do not hide ambiguity.
- Do not claim a technology, API, database, SLA, or security rule is confirmed unless the input states it.
- Technical specifications should be useful to a developer but should not pretend to be a finalized architecture.
- Keep IDs stable within this response: EPIC-001, FEAT-001, US-001, etc.
- Return the complete result using the supplied structured output schema.
"""

agent = Agent(
    name="AI Requirements Engineer",
    instructions=SYSTEM_INSTRUCTIONS,
    model=os.getenv("OPENAI_MODEL", "gpt-5.4-mini"),
    output_type=RequirementsAnalysis,
)

DEFAULT_REQUIREMENT = """We need an employee leave management system.

Employees should be able to view their leave balance and apply for leave.
Managers should be able to approve or reject leave requests.
HR should be able to configure leave types and leave policies and generate reports.
Employees should receive a confirmation after submitting a request."""

st.title("🧩 AI Requirements Engineer")
st.caption("Version 1 — Requirement → Epic → Feature → User Story → Technical Spec")

requirement = st.text_area(
    "Business requirement",
    value=DEFAULT_REQUIREMENT,
    height=220,
    placeholder="Paste a business requirement, product brief, meeting notes, or rough requirement here...",
)

col1, col2 = st.columns([1, 4])
with col1:
    analyze = st.button("🚀 Analyze", type="primary", use_container_width=True)

if analyze:
    if not requirement.strip():
        st.error("Please enter a requirement.")
        st.stop()

    with st.spinner("Analyzing and decomposing the requirement..."):
        try:
            result = Runner.run_sync(agent, requirement.strip())
            analysis = result.final_output
            st.session_state["analysis"] = analysis
        except Exception as exc:
            st.error(f"Agent error: {exc}")
            st.info("Check that OPENAI_API_KEY is set and that the selected model is available.")
            st.stop()

if "analysis" in st.session_state:
    a = st.session_state["analysis"]

    st.success("Analysis completed.")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Overview", "Backlog", "Technical Spec", "QA", "Raw JSON"
    ])

    with tab1:
        st.subheader("Business understanding")
        st.write(a.summary)

        c1, c2 = st.columns(2)
        with c1:
            st.markdown("### Stakeholders / actors")
            for x in a.stakeholders:
                st.write(f"• {x}")

            st.markdown("### Functional requirements")
            for x in a.functional_requirements:
                st.write(f"• {x}")

        with c2:
            st.markdown("### Non-functional requirements")
            for x in a.non_functional_requirements:
                st.write(f"• {x}")

            st.markdown("### Business rules")
            for x in a.business_rules:
                st.write(f"• {x}")

        st.markdown("### Assumptions")
        for x in a.assumptions:
            st.write(f"• {x}")

        st.markdown("### Open questions")
        for x in a.open_questions:
            st.write(f"• {x}")

    with tab2:
        st.subheader("Epic → Feature → User Story")
        for epic in a.epics:
            st.markdown(f"## {epic.id} — {epic.name}")
            st.write(epic.description)

            for feature in epic.features:
                st.markdown(f"### {feature.id} — {feature.name}")
                st.write(feature.description)

                for story in feature.user_stories:
                    with st.expander(f"{story.id} — {story.title}"):
                        st.markdown(f"**User story:** {story.story}")
                        st.write(f"**Priority:** {story.priority}")
                        st.write(f"**Estimate:** {story.estimate}")
                        st.markdown("**Acceptance criteria**")
                        for ac in story.acceptance_criteria:
                            st.write(f"• {ac}")

                        if story.business_rules:
                            st.markdown("**Business rules**")
                            for x in story.business_rules:
                                st.write(f"• {x}")

                        if story.dependencies:
                            st.markdown("**Dependencies**")
                            for x in story.dependencies:
                                st.write(f"• {x}")

    with tab3:
        st.subheader("Technical specifications")
        for epic in a.epics:
            for feature in epic.features:
                for story in feature.user_stories:
                    t = story.technical_specification
                    st.markdown(f"## {story.id} — {story.title}")

                    if t.api:
                        st.markdown("### API")
                        for x in t.api:
                            st.code(x)

                    if t.data_model:
                        st.markdown("### Data model")
                        for x in t.data_model:
                            st.write(f"• {x}")

                    if t.validation:
                        st.markdown("### Validation")
                        for x in t.validation:
                            st.write(f"• {x}")

                    if t.security:
                        st.markdown("### Security")
                        for x in t.security:
                            st.write(f"• {x}")

                    if t.error_handling:
                        st.markdown("### Error handling")
                        for x in t.error_handling:
                            st.write(f"• {x}")

                    if t.integration:
                        st.markdown("### Integration")
                        for x in t.integration:
                            st.write(f"• {x}")

                    if t.audit_logging:
                        st.markdown("### Audit / logging")
                        for x in t.audit_logging:
                            st.write(f"• {x}")

    with tab4:
        st.subheader("Test scenarios")
        for scenario in a.test_scenarios:
            st.markdown(f"**{scenario.id} — {scenario.title}**")
            st.write(f"**Type:** {scenario.type}")
            st.write(f"**Preconditions:** {scenario.preconditions}")
            st.write(f"**Steps:** {scenario.steps}")
            st.write(f"**Expected result:** {scenario.expected_result}")

        st.subheader("Traceability")
        for item in a.traceability:
            st.write(f"**{item.source_requirement}** → {item.target_ids}")

    with tab5:
        st.download_button(
            "⬇️ Download JSON",
            data=json.dumps(a.model_dump(), indent=2),
            file_name="requirements_analysis.json",
            mime="application/json",
        )
        st.json(a.model_dump())

st.divider()
st.caption("Human review is required before treating AI-generated requirements or technical specifications as final.")
