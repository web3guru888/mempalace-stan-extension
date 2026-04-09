# MemPalace STAN Extension

Singularity Equation (A* + Stigmergy Traversal) algorithm for the MemPalace Knowledge Graph.

This extension implements Stigmergic A* Navigation (STAN) with pheromone decay, providing a biological-inspired causal traversal and optimal pathfinding between concepts in the MemPalace knowledge graph over time.

## Installation

```bash
pip install -e .
```

## Features

- Extends `mempalace` MCP server with STAN tools
- Introduces Stigmergic Pathfinding (`A*` combined with pheromones)
- Upgrades `triples` SQLite table to support `pheromone_level`

## Usage

This acts as a "plug-and-play" extension for MemPalace. Through your usual Claude MCP integration with MemPalace, you will now have access to STAN tools.
