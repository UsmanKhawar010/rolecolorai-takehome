"""
This file defines keyword lists for each RoleColor used in RoleColorAI.

The idea is simple:
Different team contribution styles tend to use different language in resumes.
These keyword lists capture those patterns in a lightweight, rule-based way.

The lists will be used later to:
- Scan resume text
- Count keyword matches per RoleColor
- Generate a normalized RoleColor score

What each list represents:
- BUILDER_KEYWORDS:
  Language related to creating new systems, architecture, strategy, and long-term thinking.

- ENABLER_KEYWORDS:
  Language related to collaboration, cross-team work, coordination, and communication.

- THRIVER_KEYWORDS:
  Language related to fast-paced execution, ownership, pressure handling, and delivery.

- SUPPORTEE_KEYWORDS:
  Language related to reliability, maintenance, documentation, testing, and system stability.
"""




BUILDER_KEYWORDS = [
    "strategy",
    "vision",
    "roadmap",
    "architecture",
    "system design",
    "scalable",
    "greenfield",
    "built from scratch",
    "innovation",
    "prototype",
    "experimentation",
    "launched",
    "product thinking",
    "technical leadership",
    "long-term",
    "transformation",
    "modernization",
]

ENABLER_KEYWORDS = [
    "collaboration",
    "cross-functional",
    "stakeholder management",
    "partnered with",
    "alignment",
    "coordination",
    "facilitated",
    "communication",
    "influence",
    "consensus",
    "requirements gathering",
    "translated (business to technical)",
    "unblocked",
    "onboarding",
    "mentorship",
    "user feedback",
    "customer-facing",
]

THRIVER_KEYWORDS = [
    "ownership",
    "fast-paced",
    "ambiguity",
    "deadline-driven",
    "execution",
    "delivered",
    "bias for action",
    "rapid iteration",
    "high-pressure",
    "incident response",
    "on-call",
    "triage",
    "firefighting",
    "resilience",
    "shipped quickly",
    "prioritization",
    "accountable",
    "results-driven",
]

SUPPORTEE_KEYWORDS = [
    "reliability",
    "stability",
    "maintenance",
    "monitoring",
    "observability",
    "documentation",
    "playbooks",
    "refactoring",
    "bug fixes",
    "testing",
    "ci/cd",
    "quality",
    "performance tuning",
    "security",
    "compliance",
    "incident prevention",
    "uptime",
    "automation",
]

ROLECOLOR_KEYWORDS = {
    "Builder": BUILDER_KEYWORDS,
    "Enabler": ENABLER_KEYWORDS,
    "Thriver": THRIVER_KEYWORDS,
    "Supportee": SUPPORTEE_KEYWORDS,
}
