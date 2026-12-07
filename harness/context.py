class ContextBuilder:
    """Build bounded prompt context (character budget, not token budget)."""
    def __init__(self, max_chars=12000):
        if max_chars < 256: raise ValueError("max_chars must be >= 256")
        self.max_chars = max_chars
    def build(self, task, memory=None):
        head = f"## Task\n{task.strip()}"
        extra = "\n".join(f"- {k}: {v}" for k, v in (memory or {}).items())
        if not extra: return head[:self.max_chars]
        room = max(0, self.max_chars - len(head) - 32)
        return head[:self.max_chars] + (f"\n\n## Context (truncated)\n{extra[-room:]}" if room else "")
