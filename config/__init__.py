"""
配置模块 - 统一存放应用配置与风险模型参数

包含：
- strings.py: 国际化字符串
- ui_config.py: UI样式与布局配置
- risk_config.py: 风险模型参数（基于DB4403/T 5-2024等标准）
"""

from .strings import STRINGS, get_string
from .ui_config import (
    COLORS,
    RISK_LEVELS,
    FONTS,
    LAYOUT,
    CHART_STYLES,
    PAGE_CONFIG,
    UI_CONFIG,
    get_css_template,
)
from .risk_config import (
    RISK_FORMULA,
    CONTROL_MEASURES,
    COMBINED_EFFECT,
    RISK_THRESHOLDS,
    EXPONENTIAL_DECAY,
    SCENARIO_DEFAULTS,
    RISK_INSIGHTS,
    RISK_CONFIG,
    get_risk_level_info,
)

__all__ = [
    # 国际化
    'STRINGS',
    'get_string',
    # UI配置
    'COLORS',
    'RISK_LEVELS',
    'FONTS',
    'LAYOUT',
    'CHART_STYLES',
    'PAGE_CONFIG',
    'UI_CONFIG',
    'get_css_template',
    # 风险配置
    'RISK_FORMULA',
    'CONTROL_MEASURES',
    'COMBINED_EFFECT',
    'RISK_THRESHOLDS',
    'EXPONENTIAL_DECAY',
    'SCENARIO_DEFAULTS',
    'RISK_INSIGHTS',
    'RISK_CONFIG',
    'get_risk_level_info',
]
