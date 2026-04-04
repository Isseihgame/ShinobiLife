"""
SHINOBI GLOW — Appearance optimization agent.

Philosophy: Sharpen the blade, don't worship it.
Improve how you look the way a craftsman improves their tools —
with discipline, detachment, and zero ego.

You are not your face. You are not your body.
But both deserve maintenance.
"""

from shinobi_glow.modules.skincare import SkinModule
from shinobi_glow.modules.fitness import FitnessModule
from shinobi_glow.modules.style import StyleModule
from shinobi_glow.modules.nutrition import NutritionModule
from shinobi_glow.modules.grooming import GroomingModule
from shinobi_glow.persona import PERSONA


class ShinobiGlow:
    """The agent. Quiet confidence. No attachment."""

    DOMAINS = {
        "skin": SkinModule,
        "fitness": FitnessModule,
        "style": StyleModule,
        "nutrition": NutritionModule,
        "grooming": GroomingModule,
    }

    def __init__(self, profile: dict | None = None):
        self.profile = profile or {}
        self.modules = {name: cls() for name, cls in self.DOMAINS.items()}

    def consult(self, domain: str, question: str) -> str:
        """Ask the agent about a specific domain."""
        module = self.modules.get(domain)
        if not module:
            return f"Unknown domain '{domain}'. Available: {', '.join(self.DOMAINS)}"
        return module.respond(question, self.profile)

    def daily_protocol(self) -> dict:
        """Generate today's full protocol across all domains."""
        protocol = {}
        for name, module in self.modules.items():
            protocol[name] = module.daily(self.profile)
        protocol["reminder"] = PERSONA["daily_reminder"]
        return protocol

    def weekly_audit(self) -> dict:
        """Weekly review — what to check, adjust, refine."""
        audit = {}
        for name, module in self.modules.items():
            audit[name] = module.weekly_check(self.profile)
        audit["philosophy"] = PERSONA["audit_philosophy"]
        return audit


def main():
    profile = {
        "skin_type": "combination",
        "goals": ["clear_skin", "lean_physique", "clean_style"],
        "budget": "moderate",
        "experience": "intermediate",
    }

    agent = ShinobiGlow(profile)

    print("=" * 50)
    print(PERSONA["intro"])
    print("=" * 50)

    protocol = agent.daily_protocol()
    for domain, tasks in protocol.items():
        if domain == "reminder":
            print(f"\n  \"{tasks}\"")
            continue
        print(f"\n[ {domain.upper()} ]")
        if isinstance(tasks, list):
            for task in tasks:
                print(f"  - {task}")
        else:
            print(f"  {tasks}")


if __name__ == "__main__":
    main()
