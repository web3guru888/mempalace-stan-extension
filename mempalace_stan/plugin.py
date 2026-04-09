"""STAN (Stigmergic A* Navigation) tools and plugin registration for MemPalace."""

from .stan_kg import StanKnowledgeGraphExtension

# Global tick and registry placeholder
_pheromone_decay_tick = 0
_stan_kg_extension = None

def get_stan_extension():
    global _stan_kg_extension
    if _stan_kg_extension is None:
        try:
            from mempalace.mcp_server import _kg
            _stan_kg_extension = StanKnowledgeGraphExtension(_kg)
            _stan_kg_extension.apply_migrations()
        except ImportError:
            raise RuntimeError("Cannot initialize STAN extension without mempalace.mcp_server.")
    return _stan_kg_extension


def tool_kg_stigmergic_astar(start_entity: str, target_entity: str, influence: float = 0.7, max_depth: int = 5):
    """Find optimal learned path leveraging stigmergic pheromone edge weights."""
    ext = get_stan_extension()
    return {"path": ext.stigmergic_astar(start_entity, target_entity, influence=influence, max_depth=max_depth)}


def tool_kg_deposit_pheromone(subject: str, predicate: str, object: str, amount: float = 1.0):
    """Deposit pheromone on a successful path to influence future A* queries."""
    global _pheromone_decay_tick
    ext = get_stan_extension()
    
    ext.deposit_pheromone(subject, predicate, object, amount=amount)
    
    # Tick decay
    _pheromone_decay_tick += 1
    if _pheromone_decay_tick % 50 == 0:
        ext.evaporate_pheromones(decay_rate=0.1)
        
    return {"success": True, "fact": f"{subject} → {predicate} → {object}", "amount": amount}


STAN_TOOLS = {
    "mempalace_kg_stigmergic_astar": {
        "description": "Find an optimal path between two concepts using STAN (Stigmergic A* Navigation). Uses pheromone trails accumulated from past traversals to find fast paths.",
        "input_schema": {
            "type": "object",
            "properties": {
                "start_entity": {"type": "string", "description": "Starting concept or node"},
                "target_entity": {"type": "string", "description": "Target concept or node"},
                "influence": {"type": "number", "description": "How much pheromones discount cost (default 0.7)"},
                "max_depth": {"type": "integer", "description": "Maximum depth to search (default 5)"}
            },
            "required": ["start_entity", "target_entity"],
        },
        "handler": tool_kg_stigmergic_astar,
    },
    "mempalace_kg_deposit_pheromone": {
        "description": "Deposit pheromone on a successful edge to reinforce it for future A* pathfinding queries.",
        "input_schema": {
            "type": "object",
            "properties": {
                "subject": {"type": "string", "description": "Start entity of the edge"},
                "predicate": {"type": "string", "description": "Relationship type"},
                "object": {"type": "string", "description": "End entity of the edge"},
                "amount": {"type": "number", "description": "Amount to deposit (default 1.0)"}
            },
            "required": ["subject", "predicate", "object"],
        },
        "handler": tool_kg_deposit_pheromone,
    },
}

class StanPlugin:
    """Plugin hook for MemPalace."""
    def get_tools(self):
        return STAN_TOOLS
