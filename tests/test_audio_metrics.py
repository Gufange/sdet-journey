"""第 1 周：pytest 基础练习——音频质量判定。

覆盖：断言、参数化、异常断言、标记、Allure 步骤。
"""
import allure
import pytest

from utils.audio_metrics import (
    calc_dropout_rate,
    is_dropout_ok,
    is_latency_ok,
    judge_disconnect,
)


@allure.feature("音频质量")
@allure.story("延时判定")
class TestLatency:
    @pytest.mark.smoke
    @pytest.mark.parametrize(
        "latency_ms, expected",
        [
            (50, True),
            (199, True),
            (200, True),
            (201, False),
            (800, False),
        ],
        ids=["50ms", "199ms", "边界200ms", "201ms", "800ms"],
    )
    def test_latency_threshold(self, latency_ms, expected):
        with allure.step(f"校验 {latency_ms}ms 延时"):
            assert is_latency_ok(latency_ms) is expected

    def test_latency_negative_should_raise(self):
        with allure.step("负数延时应当报错"):
            with pytest.raises(ValueError):
                is_latency_ok(-1)


@allure.feature("音频质量")
@allure.story("丢包率")
class TestDropout:
    @pytest.mark.parametrize(
        "sent, lost, expected_rate",
        [
            (1000, 0, 0.0),
            (1000, 10, 0.01),
            (1000, 50, 0.05),
        ],
    )
    def test_dropout_rate(self, sent, lost, expected_rate):
        assert calc_dropout_rate(sent, lost) == pytest.approx(expected_rate)

    def test_dropout_rate_boundary(self):
        # 1% 是阈值，刚好等于阈值应判定为通过
        assert is_dropout_ok(1000, 10) is True
        assert is_dropout_ok(1000, 11) is False

    def test_dropout_invalid_input(self):
        with pytest.raises(ValueError):
            calc_dropout_rate(0, 0)
        with pytest.raises(ValueError):
            calc_dropout_rate(100, 101)


@allure.feature("音频质量")
@allure.story("断连判定")
class TestDisconnect:
    @pytest.mark.parametrize(
        "gap_ms, expected",
        [
            (100, "ok"),
            (500, "jitter"),
            (1000, "jitter"),
            (1001, "disconnect"),
            (5000, "disconnect"),
        ],
        ids=["100ms", "500ms", "边界1000ms", "1001ms", "5000ms"],
    )
    def test_judge_disconnect(self, gap_ms, expected):
        assert judge_disconnect(gap_ms) == expected
