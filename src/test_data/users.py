from src.core import get_environment
from src.models import User

__all__ = [
    "STANDARD_USER",
    "LOCKED_OUT_USER",
    "PROBLEM_USER",
    "PERFORMANCE_GLITCH_USER",
    "ERROR_USER",
    "VISUAL_USER",
    "ALL_USERS",
    "AUTHENTICATED_USERS",
]


_env = get_environment()


STANDARD_USER = User(
    username=_env.standard_username,
    password=_env.password,
)

LOCKED_OUT_USER = User(
    username=_env.locked_out_username,
    password=_env.password,
)

PROBLEM_USER = User(
    username=_env.problem_username,
    password=_env.password,
)

PERFORMANCE_GLITCH_USER = User(
    username=_env.performance_glitch_username,
    password=_env.password,
)

ERROR_USER = User(
    username=_env.error_username,
    password=_env.password,
)

VISUAL_USER = User(
    username=_env.visual_username,
    password=_env.password,
)


ALL_USERS: tuple[User, ...] = (
    STANDARD_USER,
    LOCKED_OUT_USER,
    PROBLEM_USER,
    PERFORMANCE_GLITCH_USER,
    ERROR_USER,
    VISUAL_USER,
)

AUTHENTICATED_USERS: tuple[User, ...] = (
    STANDARD_USER,
    PROBLEM_USER,
    PERFORMANCE_GLITCH_USER,
    ERROR_USER,
    VISUAL_USER,
)
