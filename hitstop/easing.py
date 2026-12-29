"""How a move gets from one pose to the next. Every curve takes 0..1 and starts at 0."""
import math


def clamp(v):
    return max(0.0, min(1.0, v))


def lerp(a, b, k):
    return a + (b - a) * k


def linear(k):
    return k


def ease_in(k):
    """Slow start, full speed at the end. Falling, charging, the way into a hit."""
    return k ** 2.4


def ease_out(k):
    """Full speed at the start, soft stop. Jumping up, sliding to a halt."""
    return 1 - (1 - k) ** 3


def ease_in_out(k):
    """Soft on both ends. Walking back home."""
    return k * k * k * (k * (k * 6 - 15) + 10)


def snap(k):
    """Almost there in the first few frames. Being thrown back by a hit."""
    return 1 - (1 - k) ** 5


def back(k, overshoot=1.9):
    """Goes a little too far and comes back. The wind-up before an attack."""
    k -= 1
    return k * k * ((overshoot + 1) * k + overshoot) + 1


def spring(k, turns=2.2, damping=5.0):
    """Wobbles around the target until it settles. Jelly after a landing."""
    return 1 - math.exp(-damping * k) * math.cos(turns * 2 * math.pi * k)


def throw(k):
    """Nearly even speed with soft ends. Sideways travel during a jump."""
    return lerp(k, ease_in_out(k), .3)
