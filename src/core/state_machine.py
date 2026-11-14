"""
BookingState — deterministic state machine for the booking session lifecycle.
Prevents illegal state transitions and provides diagnostic context.
"""

from enum import Enum, auto


class BookingState(Enum):
    UNAUTHENTICATED    = auto()  # No active session
    AUTHENTICATED      = auto()  # Logged in, session valid
    CENTER_SELECTED    = auto()  # Center & category confirmed
    MONITORING_SLOTS   = auto()  # Polling the calendar
    SLOT_LOCKED        = auto()  # Appointment slot reserved
    AWAITING_VERIFICATION = auto()  # Selfie/identity step active
    PENDING_CONFIRMATION  = auto()  # Verification passed, awaiting final submit
    COMPLETED          = auto()  # Official booking reference received
    ABORTED            = auto()  # Cancelled or unrecoverable error


# Valid transitions: state -> set of allowed next states
_TRANSITIONS: dict[BookingState, set[BookingState]] = {
    BookingState.UNAUTHENTICATED:       {BookingState.AUTHENTICATED, BookingState.ABORTED},
    BookingState.AUTHENTICATED:         {BookingState.CENTER_SELECTED, BookingState.UNAUTHENTICATED, BookingState.ABORTED},
    BookingState.CENTER_SELECTED:       {BookingState.MONITORING_SLOTS, BookingState.ABORTED},
    BookingState.MONITORING_SLOTS:      {BookingState.SLOT_LOCKED, BookingState.ABORTED},
    BookingState.SLOT_LOCKED:           {BookingState.AWAITING_VERIFICATION, BookingState.ABORTED},
    BookingState.AWAITING_VERIFICATION: {BookingState.PENDING_CONFIRMATION, BookingState.SLOT_LOCKED, BookingState.ABORTED},
    BookingState.PENDING_CONFIRMATION:  {BookingState.COMPLETED, BookingState.ABORTED},
    BookingState.COMPLETED:             set(),
    BookingState.ABORTED:               set(),
}


def transition(current: BookingState, target: BookingState) -> BookingState:
    """
    Validates and executes a state transition.
    Raises ValueError on illegal transitions.
    """
    allowed = _TRANSITIONS.get(current, set())
    if target not in allowed:
        raise ValueError(
            f"Illegal state transition: {current.name} -> {target.name}. "
            f"Allowed: {[s.name for s in allowed]}"
        )
    return target
