"""拒答门控（设计第 5 节）。返回 True 表示在生成前直接拒答。"""
STRATEGIES = ("R1", "R2", "R3")


def pre_refuse(strategy, out_of_scope, top1_cosine, tau=None):
    if strategy == "R1":
        return bool(out_of_scope)
    if strategy == "R2":
        return False
    if strategy == "R3":
        if tau is None:
            raise ValueError("R3 需要阈值 tau。")
        return bool(out_of_scope) and top1_cosine < tau
    raise ValueError(f"未知策略：{strategy}")


def final_refused(strategy, out_of_scope, top1_cosine, generation_refused, tau=None):
    """前置门控拒答，或通过门控后生成阶段自行拒答（提示词要求的拒答句式）。"""
    return pre_refuse(strategy, out_of_scope, top1_cosine, tau) or bool(generation_refused)
