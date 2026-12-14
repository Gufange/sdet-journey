# sdet-journey

测开 + AI 测试学习项目（第 1 周：pytest 基础）

## 环境

- Python 3.12
- pytest 8.4.2
- allure-pytest

## 运行

```bat
python -m pytest -v --alluredir=allure-results
allure serve allure-results
```

## 目录

```
sdet-journey/
├── tests/
│   └── test_audio_metrics.py   用例
├── utils/
│   └── audio_metrics.py        被测逻辑（音频质量判定）
├── pytest.ini                  配置
└── requirements.txt
```
