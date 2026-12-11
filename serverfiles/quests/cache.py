"""Cache of loaded quests: running quests are pinned, the rest is a small LRU."""
import os
import threading
from collections import OrderedDict

from serverfiles.quests.models import Quest


class QuestCache:
    """
    ``loader(quest_id) -> (quest, stamps)`` reads a quest; ``stamps`` = [(path, mtime_ns | None)]
    of every file it was built from.

    * pinned (running) quests – entered by an owner and not yet closed – are never evicted and
      never re-read, so a quest cannot change under a player while it is running
    * all other quests are kept in a small LRU and re-read when one of their files changed
    """

    def __init__(self, loader, max_idle: int = 32):
        self._loader = loader
        self._max_idle = max_idle
        self._lock = threading.RLock()
        self._idle: OrderedDict = OrderedDict()   # quest_id -> (quest, stamps)
        self._running: dict = {}                  # quest_id -> [quest, stamps, set(owners)]
        self._pinned_by: dict = {}                # owner -> quest_id

    @staticmethod
    def _fresh(stamps) -> bool:
        for path, mtime in stamps:
            try:
                current = os.stat(path).st_mtime_ns
            except OSError:
                current = None
            if current != mtime:
                return False
        return True

    def get(self, quest_id: int) -> Quest:
        with self._lock:
            running = self._running.get(quest_id)
            if running is not None:
                return running[0]
            cached = self._idle.get(quest_id)
            if cached is not None and self._fresh(cached[1]):
                self._idle.move_to_end(quest_id)
                return cached[0]
            quest, stamps = self._loader(quest_id)
            self._idle[quest_id] = (quest, stamps)
            self._idle.move_to_end(quest_id)
            while len(self._idle) > self._max_idle:
                self._idle.popitem(last=False)
            return quest

    def pin(self, quest_id: int, owner: object) -> None:
        """``owner`` now runs ``quest_id`` (a previous quest of the owner is released)."""
        with self._lock:
            if self._pinned_by.get(owner) == quest_id:
                return
            self.release(owner)
            quest = self.get(quest_id)
            entry = self._running.get(quest_id)
            if entry is None:
                _, stamps = self._idle.pop(quest_id)
                entry = self._running[quest_id] = [quest, stamps, set()]
            entry[2].add(owner)
            self._pinned_by[owner] = quest_id

    def release(self, owner) -> None:
        """The owner closed (or replaced) its quest; unused quests go back to the LRU."""
        with self._lock:
            quest_id = self._pinned_by.pop(owner, None)
            entry = self._running.get(quest_id)
            if entry is None:
                return
            entry[2].discard(owner)
            if not entry[2]:
                del self._running[quest_id]
                self._idle[quest_id] = (entry[0], entry[1])

    def running(self) -> dict:
        """{quest_id: number of owners} (diagnostics / tests)."""
        with self._lock:
            return {qid: len(e[2]) for qid, e in self._running.items()}
