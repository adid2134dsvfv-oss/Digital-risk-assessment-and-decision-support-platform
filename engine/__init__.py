"""
工业安全风险管控沙盒模拟器 - 核心引擎模块

本模块包含风险模拟的核心计算逻辑和场景定义，
用于支持Streamlit前端的数据驱动决策分析。

模块内容:
    - models.py: RiskSimulator核心类，实现风险计算模型
    - scenarios.py: 预设工厂场景数据定义

作者: AI Assistant
版本: 1.0.0
"""

from .models import RiskSimulator
from .scenarios import SCENARIOS, get_scenario_names, get_scenario_config

__all__ = [
    'RiskSimulator',
    'SCENARIOS', 
    'get_scenario_names',
    'get_scenario_config'
]

__version__ = '1.0.0'
