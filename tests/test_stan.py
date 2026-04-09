import pytest
import sqlite3
from pathlib import Path
from mempalace.knowledge_graph import KnowledgeGraph
from mempalace_stan.stan_kg import StanKnowledgeGraphExtension

@pytest.fixture
def temp_kg(tmp_path):
    kg_path = tmp_path / "test_kg.sqlite3"
    kg = KnowledgeGraph(db_path=str(kg_path))
    return kg

@pytest.fixture
def stan_ext(temp_kg):
    ext = StanKnowledgeGraphExtension(temp_kg)
    ext.apply_migrations()
    return ext

def test_migration_adds_pheromone_column(temp_kg, stan_ext):
    conn = temp_kg._conn()
    cursor = conn.execute("PRAGMA table_info(triples)")
    columns = [row[1] for row in cursor.fetchall()]
    conn.close()
    assert "pheromone_level" in columns

def test_deposit_and_evaporate(temp_kg, stan_ext):
    # Add an edge
    temp_kg.add_triple("A", "knows", "B")
    
    # Deposit pheromone
    stan_ext.deposit_pheromone("A", "knows", "B", amount=5.0)
    
    neighbors = stan_ext.get_neighbors_with_pheromones(temp_kg._entity_id("A"))
    assert len(neighbors) == 1
    assert neighbors[0]["pheromone"] == 5.0
    
    # Evaporate
    stan_ext.evaporate_pheromones(decay_rate=0.5)
    
    neighbors = stan_ext.get_neighbors_with_pheromones(temp_kg._entity_id("A"))
    assert neighbors[0]["pheromone"] == 2.5

def test_stigmergic_astar(temp_kg, stan_ext):
    # Construct a little DAG
    # A -> B -> C (long path)
    # A -> D -> C (short path with pheromones)
    temp_kg.add_triple("A", "knows", "B")
    temp_kg.add_triple("B", "knows", "C")
    
    temp_kg.add_triple("A", "knows", "D")
    temp_kg.add_triple("D", "knows", "C")
    
    # Before pheromones, they might be equal cost. Let's see what happens.
    # Now add pheromones to the D route.
    stan_ext.deposit_pheromone("A", "knows", "D", amount=10.0)
    stan_ext.deposit_pheromone("D", "knows", "C", amount=10.0)
    
    path = stan_ext.stigmergic_astar("A", "C")
    
    assert path is not None
    assert len(path) == 2
    from_nodes = []
    to_nodes = []
    for step in path:
        res1 = temp_kg._conn().execute("SELECT name FROM entities WHERE id=?", (step["from"],)).fetchone()
        from_nodes.append(res1[0] if res1 else step["from"])
        res2 = temp_kg._conn().execute("SELECT name FROM entities WHERE id=?", (step["to"],)).fetchone()
        to_nodes.append(res2[0] if res2 else step["to"])
    assert from_nodes == ["A", "D"]
    assert to_nodes == ["D", "C"]

