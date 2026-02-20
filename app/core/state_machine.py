from datetime import datetime
from enum import Enum
from typing import Optional

class CoreState(Enum):
    IDLE = "IDLE"
    AWAITING_QUANTITY = "AWAITING_QUANTITY"
    AWAITING_CLARIFICATION = "AWAITING_CLARIFICATION"

class StateMachine:
    @staticmethod
    def get_initial_state() -> CoreState:
        return CoreState.IDLE

    @staticmethod
    def transition(current_state: CoreState, event: str) -> CoreState:
        # Implement transitions based on events.
        # For our simple system, we might not need an explicit event model yet,
        # but structured state management is good.
        if event == "CLARIFICATION_REQUESTED":
            return CoreState.AWAITING_CLARIFICATION
        elif event == "CLARIFICATION_RESOLVED":
            return CoreState.IDLE
        elif event == "QUANTITY_REQUESTED":
            return CoreState.AWAITING_QUANTITY
        elif event == "DONE":
            return CoreState.IDLE
        return current_state
