# PR Title: docs: Add STAN extension to Community Plugins

## Description

Hi Ben,

Following up on your feedback in PR #272, we completely agree that keeping the core MemPalace lean is the right approach. As suggested, we've extracted the STAN (Stigmergic A* Navigation / Singularity Equation) algorithm into a standalone, opt-in Python package that works seamlessly with MemPalace as an extension.

This PR simply adds a link to the new STAN extension in the Community Extensions section of the README, so users interested in advanced, biologically-inspired Knowledge Graph routing (combining A* search with pheromone decay over the MemPalace SQLite knowledge graph) can easily find and install it.

Thanks again for the review on #272 and the great feedback!

## Proposed README.md Addition

Please consider adding the following snippet to your `README.md` (e.g., under a "Community Plugins" or "Extensions" section):

```markdown
### Community Extensions

* [**MemPalace STAN Extension**](https://github.com/Taurus-Agents/mempalace-stan-extension) — Stigmergic A* Navigation (STAN) with pheromone decay. Provides biologically-inspired causal traversal and optimal pathfinding between concepts in the MemPalace knowledge graph.
```
