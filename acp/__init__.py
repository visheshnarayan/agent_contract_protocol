"""
Agent Contract Protocol (ACP) — proof-of-concept implementation.

Based on the position paper:
  "Position: Reliability Is a Necessary Requirement for the Agentic Web"

Core components:
  primitives  — all state enums, message types, error codes, data models
  fsm         — session lifecycle finite state machine (Figure 3)
  ccs         — Central Contract Store (Section 4.4)
  session     — ACP session orchestrator (the stateful proxy)
  agents/     — Claude-backed RequestingAgent and RespondingAgent
  noise/      — fault injection layer for experiments (Section 5.1)
"""
from acp.primitives import (
    SessionState,
    MessageType,
    ErrorCode,
    AgentRole,
    TerminationReason,
    NoiseType,
    Contract,
    ContractRevision,
    ACPMessage,
    Interpretation,
    ErrorObject,
    ExecutionResult,
    SessionMetrics,
    AuditEntry,
)
from acp.fsm import SessionFSM, InvalidTransitionError, VALID_TRANSITIONS
from acp.ccs import CentralContractStore, SessionRecord
from acp.sqlite_ccs import SQLiteContractStore
from acp.session import ACPSession, SessionConfig

__all__ = [
    "SessionState", "MessageType", "ErrorCode", "AgentRole",
    "TerminationReason", "NoiseType",
    "Contract", "ContractRevision", "ACPMessage", "Interpretation",
    "ErrorObject", "ExecutionResult", "SessionMetrics", "AuditEntry",
    "SessionFSM", "InvalidTransitionError", "VALID_TRANSITIONS",
    "CentralContractStore", "SessionRecord",
    "SQLiteContractStore",
    "ACPSession", "SessionConfig",
]
