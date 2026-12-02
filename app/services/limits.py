import math
import time
from collections import OrderedDict, deque
from collections.abc import Callable


class Cooldown:
    """Lets one claim through, then refuses every other until `seconds` have passed since the one let through.

    `claim()` asks and starts the window in one step and never waits: two requests that arrive together cannot both
    be let through. A refused claim changes nothing, so asking again inside the window does not move its end.
    `seconds` of 0 means no cooldown. The clock is a function that returns seconds; the default one cannot be set
    back, as a wall clock can. Nothing here sleeps."""

    def __init__(self, seconds: float, clock: Callable[[], float] = time.monotonic) -> None:
        if not seconds >= 0:  # written this way round so that "not a number" is refused too: it would never refuse
            raise ValueError("a cooldown lasts 0 seconds or more")
        self.seconds = seconds
        self.clock = clock
        self.ends: float | None = None  # the clock's time at which the window ends; None until a claim is let through

    def claim(self) -> float:
        """0 for a claim that is let through, which starts the window; else the seconds left of it, more than 0."""
        now = self.clock()
        # At the window's very end the claim is let through: nothing is left of the window, and a refusal that
        # returned 0 could not be told from being let through.
        if self.ends is not None and now < self.ends:
            return self.ends - now
        self.ends = now + self.seconds
        return 0.0


class RateLimiter:
    """Limits each key to `limit` claims in a sliding window, retaining at most `max_clients` keys."""

    def __init__(
        self,
        limit: int,
        window_seconds: float,
        clock: Callable[[], float] = time.monotonic,
        max_clients: int = 1024,
    ) -> None:
        if limit < 1:
            raise ValueError("a rate limit allows at least one request")
        if not window_seconds > 0:
            raise ValueError("a rate-limit window lasts more than 0 seconds")
        if max_clients < 1:
            raise ValueError("a rate limiter tracks at least one client")
        self.limit = limit
        self.window_seconds = window_seconds
        self.clock = clock
        self.max_clients = max_clients
        self.requests: OrderedDict[str, deque[float]] = OrderedDict()

    def claim(self, key: str) -> int:
        now = self.clock()
        requests = self.requests.get(key)
        if requests is None:
            requests = deque()
            self.requests[key] = requests
        else:
            self.requests.move_to_end(key)

        while requests and now - requests[0] >= self.window_seconds:
            requests.popleft()

        if len(requests) >= self.limit:
            return max(1, math.ceil(self.window_seconds - (now - requests[0])))

        requests.append(now)
        while len(self.requests) > self.max_clients:
            self.requests.popitem(last=False)
        return 0
