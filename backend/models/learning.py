"""Shared learning vocabulary used by personas and, later, the curriculum."""

from enum import StrEnum


class CurriculumTopic(StrEnum):
    PROGRAMMING_FUNDAMENTALS = "programming_fundamentals"
    DATA_STRUCTURES_AND_ALGORITHMS = "data_structures_and_algorithms"
    OOP_AND_FUNCTIONAL_PROGRAMMING = "oop_and_functional_programming"
    SOFTWARE_DESIGN_PRINCIPLES = "software_design_principles"
    CLEAN_CODE_AND_MAINTAINABILITY = "clean_code_and_maintainability"
    TESTING_STRATEGIES = "testing_strategies"
    DEBUGGING_AND_TROUBLESHOOTING = "debugging_and_troubleshooting"
    DATABASE_FUNDAMENTALS = "database_fundamentals"
    API_DESIGN = "api_design"
    SYSTEM_DESIGN = "system_design"
    DISTRIBUTED_SYSTEMS = "distributed_systems"
    SECURITY_FUNDAMENTALS = "security_fundamentals"
    PERFORMANCE_AND_RELIABILITY = "performance_and_reliability"
    ENGINEERING_JUDGEMENT = "engineering_judgement"
    AGENTIC_ENGINEERING_PRACTICES = "agentic_engineering_practices"


class LearningMode(StrEnum):
    LEARN = "learn"
    PRACTICE = "practice"
    REVERSE_ENGINEER = "reverse_engineer"
    CHALLENGE = "challenge"
    COMPARE = "compare"
    REFLECT = "reflect"
    AGENT_ORCHESTRATION = "agent_orchestration"


class Difficulty(StrEnum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
