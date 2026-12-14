"""音频质量判定逻辑（被测对象，纯函数便于单元测试）。"""

LATENCY_THRESHOLD_MS = 200      # 端到端延时上限
DROPOUT_RATE_THRESHOLD = 0.01   # 丢包率上限 1%
DISCONNECT_THRESHOLD_MS = 1000  # 断连判定阈值


def is_latency_ok(latency_ms: float, threshold_ms: float = LATENCY_THRESHOLD_MS) -> bool:
    """端到端延时是否达标。"""
    if latency_ms < 0:
        raise ValueError("延时不能为负数")
    return latency_ms <= threshold_ms


def calc_dropout_rate(sent: int, lost: int) -> float:
    """计算丢包率。"""
    if sent <= 0:
        raise ValueError("发送包数必须大于 0")
    if lost < 0 or lost > sent:
        raise ValueError("丢包数必须在 0 到 sent 之间")
    return lost / sent


def is_dropout_ok(sent: int, lost: int, threshold: float = DROPOUT_RATE_THRESHOLD) -> bool:
    """丢包率是否达标。"""
    return calc_dropout_rate(sent, lost) <= threshold


def judge_disconnect(gap_ms: float, threshold_ms: float = DISCONNECT_THRESHOLD_MS) -> str:
    """根据音频间隔判断是否断连：ok / jitter / disconnect。"""
    if gap_ms < 0:
        raise ValueError("间隔不能为负数")
    if gap_ms <= 200:
        return "ok"
    if gap_ms <= threshold_ms:
        return "jitter"
    return "disconnect"
