from mega_toy import UltimateToy


def test_oracle_contains_topic():
    toy = UltimateToy(seed=7)
    out = toy.prophecy("写代码")
    assert "写代码" in out


def test_forge_not_enough_coins():
    toy = UltimateToy(seed=1)
    toy.state.coins = 0
    out = toy.forge_gadget()
    assert "金币不足" in out


def test_duel_invalid_action():
    toy = UltimateToy(seed=1)
    out = toy.duel_round("x")
    assert "输入无效" in out


def test_duel_changes_state():
    toy = UltimateToy(seed=2)
    before = (toy.state.hp, toy.state.energy, toy.state.coins)
    toy.duel_round("a")
    after = (toy.state.hp, toy.state.energy, toy.state.coins)
    assert before != after
