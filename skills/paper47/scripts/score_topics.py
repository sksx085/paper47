"""Read a JSON map of topics to six scores from stdin. Use only built-in modules."""
import json
import sys
from itertools import permutations

WEIGHTS = (20, 20, 20, 15, 15, 10)
LABELS = ("学术重要性", "创新性", "研究可行性", "材料可得性", "方法适配性", "风险可控性")


def unique_topics(pairs):
    result = {}
    for name, scores in pairs:
        if not name.strip() or name in result:
            raise ValueError("选题名称不能为空或重复")
        result[name] = scores
    return result


def weighted(scores, missing):
    return sum((missing if s is None else s) * w for s, w in zip(scores, WEIGHTS))


def compare(topics):
    if not isinstance(topics, dict) or not topics:
        raise ValueError("请输入非空的选题对象")
    results, complete = {}, {}
    for name, scores in topics.items():
        if not isinstance(scores, list) or len(scores) != 6 or any(
            s is not None and (type(s) is not int or not 1 <= s <= 5) for s in scores
        ):
            raise ValueError(f"{name} 需提供六项 1 至 5 的整数分或 null")
        missing = [label for label, s in zip(LABELS, scores) if s is None]
        lo, hi = weighted(scores, 1), weighted(scores, 5)
        if missing:
            results[name] = {"总分": None, "未评分": missing, "可能范围": [lo / 100, hi / 100]}
        else:
            results[name] = {"总分": lo / 100}
            complete[name] = lo

    out = {"逐项结果": results}
    if len(complete) == len(topics) and len(topics) > 1:
        def leaders(values):
            best = max(values.values())
            return [k for k, v in values.items() if v == best]
        initial = leaders(complete)
        changes = []
        for i, j in permutations(range(6), 2):
            new = {k: total + 5 * (topics[k][j] - topics[k][i]) for k, total in complete.items()}
            top = leaders(new)
            if top != initial:
                changes.append({"调低": LABELS[i], "调高": LABELS[j], "最高分选题": top})
        out["原权重最高分选题"] = initial
        out["转移5个百分点后最高分名单改变的情形"] = changes
    return out


if __name__ == "__main__":
    try:
        data = json.load(sys.stdin, object_pairs_hook=unique_topics)
        print(json.dumps(compare(data), ensure_ascii=False, indent=2))
    except ValueError as error:
        sys.exit(f"输入错误：{error}")
