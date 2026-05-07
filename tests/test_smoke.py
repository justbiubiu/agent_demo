from agent_demo import greet


def test_greet_default():
    assert greet() == "hello, world"


def test_greet_named():
    assert greet("agent") == "hello, agent"
