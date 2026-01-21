import pytest
from aetheros_nexus import NexusService, NexusRepository

def test_nexus_node_creation():
    repo = NexusRepository()
    service = NexusService(repo)

    node = service.create_node(dimension="test_dim", payload={"key": "value"})
    assert node.dimension == "test_dim"
    assert node.payload["key"] == "value"

    fetched = repo.get(node.node_id)
    assert fetched == node

def test_nexus_linking():
    repo = NexusRepository()
    service = NexusService(repo)

    n1 = service.create_node("dim1", {})
    n2 = service.create_node("dim2", {})

    success = service.link_nodes(n1.node_id, n2.node_id)
    assert success

    n1_fetched = repo.get(n1.node_id)
    assert n2.node_id in n1_fetched.links

def test_batch_update():
    repo = NexusRepository()
    service = NexusService(repo)

    n1 = service.create_node("dim1", {})
    n2 = service.create_node("dim2", {})
    n3 = service.create_node("dim3", {})

    updates = [
        (n1.node_id, n2.node_id),
        (n1.node_id, n3.node_id)
    ]

    service.batch_update_links(updates)

    n1_fetched = repo.get(n1.node_id)
    assert n2.node_id in n1_fetched.links
    assert n3.node_id in n1_fetched.links
