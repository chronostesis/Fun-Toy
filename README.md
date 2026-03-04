# Fun-Toy：无敌有趣终极小玩具

一个纯 Python 的命令行小玩具，包含：

- **Duel 对战模式**：攻击 / 防御 / 充能，状态会动态变化。
- **Forge 锻造模式**：消耗金币换随机道具，正收益和“翻车”并存。
- **Oracle 预言模式**：输入问题，生成带一点中二气质的宇宙建议。

## 快速开始

```bash
python3 mega_toy.py
```

## 单次预言（非交互）

```bash
python3 mega_toy.py --mode oracle --topic "我今天该做什么"
```

## 可复现实验

传入 `--seed` 固定随机性：

```bash
python3 mega_toy.py --seed 42
```

## 运行测试

```bash
pytest -q
```
