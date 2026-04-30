"""
国际化字符串配置文件

本文件集中管理应用中的所有用户界面文本，便于：
1. 统一修改文案
2. 未来多语言支持（i18n）
3. 保持代码整洁，避免硬编码

使用方式:
    from config.strings import get_string, STRINGS
    
    title = get_string('app.title')
    welcome = get_string('welcome.message')
"""

from typing import Dict, Any


# =============================================================================
# 中文简体字符串资源
# =============================================================================
STRINGS: Dict[str, Any] = {
    # =========================================================================
    # 应用级文本
    # =========================================================================
    'app': {
        'title': '工业安全风险管控沙盒模拟器',
        'subtitle': '基于数据驱动的防护层决策演练',
        'version': 'v3.0.0',
        'footer': '基于概率风险评估(PRA)方法 | 计算结果仅供参考',
    },
    
    # =========================================================================
    # 欢迎与引导
    # =========================================================================
    'welcome': {
        'title': '🏭 欢迎使用工业安全风险管控沙盒模拟器',
        'intro': '''
本工具是一个**交互式风险评估决策支持系统**，帮助管理者和工程师：

• **量化评估**不同管控措施的风险降低效果
• **成本效益分析**计算最优投入方案
• **场景对比**不同工厂环境的风险特征
• **决策支持**基于LOPA（保护层分析）理念

**适用对象：**
- 👔 管理者：关注投资回报和整体风险水平
- 🔧 工程师：深入技术参数和防护层设计
        ''',
        'quick_start': '快速开始',
        'quick_start_content': '''
1. 在左侧边栏选择**工厂场景**
2. 切换**管理者/工程师视角**
3. 调节**管控措施滑块**观察风险变化
4. 启用**场景对比模式**进行横向比较
        ''',
        'theory': '理论基础',
        'theory_content': '''
本模拟器基于以下安全工程理论：

• **LOPA（保护层分析）**：多层防护理念
• **Bow-tie模型**：风险因果关系分析
• **成本效益分析**：最优投入决策
• **概率风险评估（PRA）**：定量风险计算
        ''',
        'button_continue': '开始使用',
        'button_learn_more': '了解更多',
    },
    
    # =========================================================================
    # 侧边栏控制面板
    # =========================================================================
    'sidebar': {
        'title': '🎛️ 控制面板',
        'role_mode': {
            'title': '👤 角色模式',
            'manager': '管理者视角',
            'engineer': '工程师视角',
            'help': '切换不同角色查看不同层级的信息',
        },
        'compare_mode': {
            'title': '📊 场景对比模式',
            'enable': '启用场景对比',
            'help': '并排对比两个场景的风险指标',
            'select_label': '选择对比场景',
            'vs': 'vs',
        },
        'scenario': {
            'title': '📍 场景选择',
            'label': '当前场景',
            'help': '选择工厂场景',
            'info_title': '📋 场景信息',
            'asset': '资产',
            'severity': '严重性',
            'employees': '人数',
            'initial_protection': '初始防护',
        },
        'controls': {
            'title': '🎚️ 管控措施',
            'budget': {
                'label': '工程预算 (万元)',
                'help': '工程技术投入预算，0-200万元',
            },
            'training': {
                'label': '培训小时数',
                'help': '年度安全培训小时数，0-40小时',
            },
            'inspection': {
                'label': '巡检间隔 (天)',
                'help': '设备巡检间隔天数，越短越安全',
            },
            'emergency': {
                'label': '应急等级',
                'help': '应急预案等级（1-5），等级越高事故控制越好',
            },
        },
        'buttons': {
            'reset': '🔄 重置',
            'export': '📄 导出',
        },
    },
    
    # =========================================================================
    # 关键指标
    # =========================================================================
    'metrics': {
        'manager_view': {
            'title': '📊 经营风险概览',
            'risk_level': {
                'label': '综合风险等级',
                'delta_suffix': '',
            },
            'annual_loss': {
                'label': '年期望损失',
                'suffix': '万元/年',
            },
            'roi_period': {
                'label': '投资回报周期',
                'suffix': '月',
            },
            'high_risk_items': {
                'label': '需关注风险项',
                'suffix': '高风险类别',
            },
        },
        'engineer_view': {
            'title': '🔧 技术参数监控',
            'protection': {
                'label': '防护有效率',
                'suffix': '工程防护效果',
            },
            'human_error': {
                'label': '人因失误率',
                'suffix': '人员可靠性',
            },
            'equipment_failure': {
                'label': '设备故障率',
                'suffix': '设备可靠性',
            },
            'escalation': {
                'label': '事故扩大系数',
                'suffix': '应急控制效果',
            },
        },
    },
    
    # =========================================================================
    # 风险等级
    # =========================================================================
    'risk_levels': {
        'low': '低风险',
        'medium': '中风险',
        'high': '高风险',
        'critical': '极高风险',
    },
    
    # =========================================================================
    # 图表标题
    # =========================================================================
    'charts': {
        'radar': {
            'manager': '🎯 风险分布雷达',
            'engineer': '🎯 技术风险雷达',
            'base_risk': '基础风险',
            'current_risk': '当前风险',
        },
        'trend': {
            'title': '📈 投入-效益趋势',
            'risk_score': '风险评分',
            'annual_loss': '年损失(万)',
            'current': '当前',
            'xaxis': '工程控制预算 (万元)',
            'yaxis_left': '风险评分',
            'yaxis_right': '年期望损失 (万元)',
        },
        'heatmap': {
            'title': '🔥 风险等级演变热力图',
            'xaxis': '风险类别',
            'yaxis': '工程预算投入 (万元)',
            'colorbar': '风险值',
            'current_budget': '当前预算',
            'hint': '💡 颜色越深表示风险越高，横向观察不同投入下的风险分布',
        },
        'sensitivity': {
            'title': '🔍 管控措施敏感性分析',
            'xaxis': '风险降低幅度',
            'suggestion': '💡 **建议优先投入**: {measure} (可降低风险 {reduction:.3f})',
        },
    },
    
    # =========================================================================
    # 建议与提示
    # =========================================================================
    'suggestions': {
        'manager': {
            'title': '💼 管理决策建议',
            'high_risk': '🚨 **高风险警报**：建议立即增加安全投入，优先处理高风险类别',
            'medium_risk': '⚠️ **中等风险**：建议适度增加投入，关注风险演变趋势',
            'low_risk': '✅ **风险可控**：当前配置合理，保持现有管控措施',
            'roi_good': '💡 **投资建议**：当前投入回报周期短，具有良好成本效益',
            'roi_poor': '💡 **优化建议**：建议重新评估投入分配，寻找更高效率的管控措施',
        },
        'engineer': {
            'title': '🔍 技术优化建议',
            'manual_warning': '⚠️ 警告：直接修改技术参数将覆盖滑块计算结果',
            'manual_protection': '手动设置防护有效率',
            'manual_human_error': '手动设置人因失误率',
            'manual_equipment': '手动设置设备故障率',
            'manual_escalation': '手动设置扩大系数',
            'apply_manual': '✅ 应用手动参数设置',
            'restore_auto': '🔄 恢复滑块计算值',
            'param_applied': '技术参数已手动更新！',
        },
    },
    
    # =========================================================================
    # 场景对比
    # =========================================================================
    'comparison': {
        'title': '📊 场景对比分析模式',
        'scenario_title': '📍 {name}',
        'metrics': {
            'risk_score': '风险评分',
            'annual_loss': '年损失',
            'high_risk_count': '高风险项',
            'roi_period': 'ROI周期',
        },
        'analysis': {
            'title': '📈 对比分析总结',
            'safer': '**{scenario}** 风险评分低 **{diff:.2f}** 分，相对更安全',
            'same_score': '两个场景风险评分相同',
            'save_loss': '选择 **{scenario}** 可节省年损失 **{amount}万** 元',
            'same_loss': '两个场景年损失期望相同',
            'less_high_risk': '**{scenario}** 高风险类别更少，管控难度较低',
            'same_high_risk': '两个场景高风险类别数量相同',
        },
    },
    
    # =========================================================================
    # 工具提示
    # =========================================================================
    'tooltips': {
        'radar_base': '无管控措施时的基础风险水平',
        'radar_current': '当前管控措施下的风险水平',
        'trend_risk': '随着工程预算增加，风险评分的变化趋势',
        'trend_loss': '随着工程预算增加，年期望损失的变化趋势',
        'trend_current': '当前配置的预算和风险水平',
        'heatmap_risk': '该预算投入下的风险评分数值',
    },
    
    # =========================================================================
    # 消息通知
    # =========================================================================
    'messages': {
        'export_in_progress': '报告导出功能开发中...',
        'reset_success': '已重置为场景默认值',
        'scenario_changed': '场景已切换至: {name}',
        'mode_changed': '已切换至: {mode}',
        'compare_enabled': '场景对比模式已启用',
    },
    
    # =========================================================================
    # 参数映射
    # =========================================================================
    'param_mapping': {
        'engineering_budget': '工程投入',
        'training_hours': '培训小时',
        'inspection_interval': '巡检优化',
        'emergency_level': '应急升级',
    },
}


def get_string(key: str, **kwargs) -> str:
    """
    获取国际化字符串
    
    Args:
        key: 字符串键，使用点号分隔层级，如 'app.title'
        **kwargs: 字符串格式化参数
    
    Returns:
        本地化字符串
    
    Examples:
        >>> get_string('app.title')
        '工业安全风险管控沙盒模拟器'
        
        >>> get_string('welcome.title')
        '🏭 欢迎使用工业安全风险管控沙盒模拟器'
        
        >>> get_string('comparison.scenario_title', name='机加工车间')
        '📍 机加工车间'
    """
    keys = key.split('.')
    value = STRINGS
    
    for k in keys:
        if isinstance(value, dict) and k in value:
            value = value[k]
        else:
            # 键不存在时返回键本身作为回退
            return key
    
    # 如果值是字符串且有格式化参数
    if isinstance(value, str) and kwargs:
        try:
            return value.format(**kwargs)
        except KeyError:
            pass
    
    return value


# =============================================================================
# 便捷访问函数
# =============================================================================

def get_app_title() -> str:
    """获取应用标题"""
    return get_string('app.title')


def get_app_subtitle() -> str:
    """获取应用副标题"""
    return get_string('app.subtitle')


def get_risk_level_label(level: str) -> str:
    """
    获取风险等级标签
    
    Args:
        level: 'low', 'medium', 'high', 'critical'
    """
    return get_string(f'risk_levels.{level}')


def get_param_label(param_name: str) -> str:
    """
    获取参数中文标签
    
    Args:
        param_name: 参数名如 'engineering_budget'
    """
    return get_string(f'param_mapping.{param_name}', default=param_name)
