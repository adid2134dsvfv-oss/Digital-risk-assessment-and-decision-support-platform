"""
风险模型配置模块 - 基于工业安全标准的参数定义

本模块存放从知识库和标准中提炼的核心模型参数，所有参数均标注来源依据：
- DB4403/T 5-2024: 深圳市安全生产分级管控实施指南
- DB6101/T 3132-2022: 西安市风险分级管控和隐患排查治理规范
- IEC 61511: 过程工业安全仪表系统功能安全标准
- GB/T 33000-2016: 企业安全生产标准化基本规范
"""

from typing import Dict, List, Tuple


# =============================================================================
# 风险计算基础参数
# =============================================================================

# 风险计算核心公式参数（依据风险分级管控PPT）
RISK_FORMULA = {
    # R = L × S 公式定义
    'formula': 'R = L × S',
    'description': '风险值 = 可能性(Likelihood) × 严重性(Severity)',
    'source': '风险分级管控PPT - 基础理论',
}


# =============================================================================
# 管控措施效果参数（依据DB4403/T 5-2024）
# =============================================================================

# DB4403/T 5-2024 明确指出措施优先级顺序：
# 技术与工程措施 > 人员素养与系统管理措施 > 个体防护与应急管理措施

CONTROL_MEASURES = {
    # 工程控制措施（最高优先级）
    'engineering': {
        'name': '工程控制',
        'name_en': 'Engineering Controls',
        'priority': 1,  # 最高优先级
        # DB4403/T 5-2024: "工程控制能管控80%以上风险"
        # 模型采用上限85%，留有一定余量
        'max_reduction_rate': 0.85,
        'decay_coefficient': 4.0,  # 指数衰减系数，控制初期响应速度
        'affects': 'frequency',  # 影响危险发生频率
        'description': '通过物理防护、设备改进、工艺优化等直接消除或降低危险源',
        'source': 'DB4403/T 5-2024 第5.2.1条：工程控制为首选措施',
        'examples': [
            '机械防护罩安装',
            '自动化联锁装置',
            '通风排毒系统',
            '防爆电气改造',
            '安全距离隔离',
        ],
    },
    
    # 培训措施（管理措施的主要组成）
    'training': {
        'name': '培训投入',
        'name_en': 'Training',
        'priority': 2,
        # 培训对管理措施贡献70%权重
        'weight_in_management': 0.70,
        'decay_coefficient': 3.0,
        'affects': 'frequency',
        'description': '通过培训提升人员安全意识和操作技能，减少人为失误',
        'source': 'DB4403/T 5-2024 第5.2.2条：人员素养提升为第二优先级',
        'examples': [
            '安全操作规程培训',
            '应急处置演练',
            '危险源识别培训',
            '特种作业资质培训',
        ],
    },
    
    # 检查维护措施（管理措施的辅助组成）
    'inspection': {
        'name': '检查维护',
        'name_en': 'Inspection & Maintenance',
        'priority': 2,
        # 检查对管理措施贡献30%权重
        'weight_in_management': 0.30,
        'decay_coefficient': 2.5,
        'affects': 'frequency',
        'description': '通过定期检查和维护，及时发现并消除设备隐患',
        'source': 'DB4403/T 5-2024 第5.2.2条：系统管理措施',
        'examples': [
            '设备点巡检',
            '安全隐患排查',
            '预防性维护',
            '安全设施校验',
        ],
    },
    
    # 管理措施综合参数
    'management': {
        'name': '管理措施',
        'name_en': 'Management Measures',
        'priority': 2,
        # 培训+检查的综合最大降低率40%
        # 依据：管理措施效果次于工程措施
        'max_reduction_rate': 0.40,
        'composition': {
            'training': 0.70,
            'inspection': 0.30,
        },
        'description': '通过管理制度、培训、检查等手段间接降低风险',
        'source': 'DB4403/T 5-2024 第5.2.2条',
    },
    
    # 应急准备措施（针对后果）
    'emergency': {
        'name': '应急准备',
        'name_en': 'Emergency Preparedness',
        'priority': 3,  # 第三优先级
        # 应急措施最多降低50%后果严重度
        # 依据：应急不能阻止事故发生，只能减轻后果
        'max_reduction_rate': 0.50,
        'decay_coefficient': 1.5,  # 线性程度更高
        'affects': 'consequence',  # 影响后果严重度
        'description': '通过应急预案、演练、资源配置等减轻事故后果',
        'source': 'DB4403/T 5-2024 第5.2.3条：应急管理为最后防线',
        'examples': [
            '应急预案编制',
            '应急演练实施',
            '应急物资储备',
            '医疗救护准备',
            '消防系统配置',
        ],
    },
}


# =============================================================================
# 综合效应参数
# =============================================================================

# 多重防护层叠加效应（基于IEC 61511防护层概念）
COMBINED_EFFECT = {
    # 综合频率降低上限
    # 依据：即使所有措施到位，仍保留5%残余风险
    'max_total_freq_reduction': 0.95,
    
    # 防护层叠加公式
    # 总降低率 = 1 - (1-工程降低)×(1-管理降低)
    'combination_formula': 'multiplicative',
    'description': '各措施效果按乘法叠加，体现多重防护层概念',
    'source': 'IEC 61511 - 独立防护层(IPL)概念',
}


# =============================================================================
# 风险等级阈值（依据DB6101/T 3132-2022）
# =============================================================================

RISK_THRESHOLDS = {
    # DB6101/T 3132-2022 风险分级标准
    # 采用R=L×S计算后的风险值划分
    
    'low': {
        'level': 1,
        'name': '低风险',
        'name_en': 'Low Risk',
        'color': '#3b82f6',  # 蓝色
        'max_score': 70,
        'action_required': '日常管理，保持现有控制措施',
        'source': 'DB6101/T 3132-2022 表A.3',
    },
    
    'medium': {
        'level': 2,
        'name': '中风险',
        'name_en': 'Medium Risk',
        'color': '#eab308',  # 黄色
        'max_score': 160,
        'action_required': '需要控制，制定管控方案',
        'source': 'DB6101/T 3132-2022 表A.3',
    },
    
    'high': {
        'level': 3,
        'name': '高风险',
        'name_en': 'High Risk',
        'color': '#f97316',  # 橙色
        'max_score': 320,
        'action_required': '必须整改，优先资源配置',
        'source': 'DB6101/T 3132-2022 表A.3',
    },
    
    'critical': {
        'level': 4,
        'name': '极高风险',
        'name_en': 'Critical Risk',
        'color': '#ef4444',  # 红色
        'max_score': float('inf'),
        'action_required': '立即停止，紧急处置',
        'source': 'DB6101/T 3132-2022 表A.3',
    },
}


def get_risk_level_info(risk_score: float) -> Dict:
    """
    根据风险值获取风险等级信息
    
    Args:
        risk_score: 风险评分值
    
    Returns:
        风险等级信息字典
    """
    if risk_score <= RISK_THRESHOLDS['low']['max_score']:
        return RISK_THRESHOLDS['low']
    elif risk_score <= RISK_THRESHOLDS['medium']['max_score']:
        return RISK_THRESHOLDS['medium']
    elif risk_score <= RISK_THRESHOLDS['high']['max_score']:
        return RISK_THRESHOLDS['high']
    else:
        return RISK_THRESHOLDS['critical']


# =============================================================================
# 指数衰减模型参数
# =============================================================================

EXPONENTIAL_DECAY = {
    # 模型说明：投入与风险降低呈指数衰减关系
    # 公式：降低率 = 最大降低率 × (1 - e^(-k×投入比))
    # 
    # 物理意义：
    # - 初期投入：解决明显隐患，效果显著
    # - 后期投入：攻坚深层风险，边际效益递减
    
    'description': '投入与风险降低的非线性关系',
    'formula': 'Reduction = MaxReduction × (1 - e^(-k×Ratio))',
    'source': '工业安全工程实践 - 边际效益递减规律',
    
    # 各措施的衰减系数
    'coefficients': {
        'engineering': 4.0,   # 工程措施响应最快
        'training': 3.0,      # 培训响应较快
        'inspection': 2.5,    # 检查响应中等
        'emergency': 1.5,     # 应急响应较慢（更线性）
    },
}


# =============================================================================
# 场景默认参数
# =============================================================================

SCENARIO_DEFAULTS = {
    '机加工车间': {
        'base_hazard_frequency': 5.0,    # 次/年
        'base_consequence': 100.0,        # 万元
        'default_controls': {
            'engineering_ratio': 0.3,
            'training_ratio': 0.5,
            'inspection_ratio': 0.4,
            'emergency_ratio': 0.2,
        },
    },
    
    '化学品仓库': {
        'base_hazard_frequency': 2.0,
        'base_consequence': 500.0,
        'default_controls': {
            'engineering_ratio': 0.5,
            'training_ratio': 0.6,
            'inspection_ratio': 0.5,
            'emergency_ratio': 0.4,
        },
    },
    
    '高空作业区': {
        'base_hazard_frequency': 3.0,
        'base_consequence': 200.0,
        'default_controls': {
            'engineering_ratio': 0.4,
            'training_ratio': 0.7,
            'inspection_ratio': 0.6,
            'emergency_ratio': 0.3,
        },
    },
}


# =============================================================================
# 风险洞察模板
# =============================================================================

RISK_INSIGHTS = {
    # 基于当前风险等级和投入状态的动态洞察
    
    'critical': {
        'title': '⚠️ 极高风险警报',
        'messages': [
            "当前处于极高风险区间，建议立即停止相关作业。",
            "依据DB4403/T 5-2024，优先增加工程控制投入，可直接降低危险发生概率。",
            "工程控制是最高效的风险削减手段，初期投入效果显著。",
        ],
        'priority_action': '立即增设物理防护和联锁装置',
    },
    
    'high': {
        'title': '🔶 高风险警示',
        'messages': [
            "当前处于高风险区间，必须制定整改计划。",
            "建议优先将工程控制投入提升至50%以上，可快速降低风险等级。",
            "培训投入边际效益较高，可作为工程控制的补充手段。",
        ],
        'priority_action': '增加工程控制投入，同步强化培训',
    },
    
    'medium': {
        'title': '⚡ 中风险提示',
        'messages': [
            "当前处于中风险区间，需要持续关注。",
            "建议优化投入结构，工程控制与培训投入保持平衡。",
            "检查维护投入可及时发现隐患，防止风险升级。",
        ],
        'priority_action': '优化投入结构，加强日常检查',
    },
    
    'low': {
        'title': '✅ 低风险状态',
        'messages': [
            "当前风险可控，保持现有管控措施即可。",
            "建议维持定期检查，确保控制措施持续有效。",
            "可适当减少投入以节约成本，但不应低于当前水平的70%。",
        ],
        'priority_action': '保持现状，定期复查',
    },
    
    # 基于投入结构的专项洞察
    'engineering_low': {
        'condition': 'engineering_ratio < 0.3',
        'message': "工程控制投入偏低。依据DB4403/T 5-2024，工程控制是最高效的措施，建议优先增加。",
    },
    
    'training_low': {
        'condition': 'training_ratio < 0.3',
        'message': "培训投入不足。人员素养是系统安全的重要保障，建议加强培训。",
    },
    
    'emergency_low': {
        'condition': 'emergency_ratio < 0.2 and risk_score > 160',
        'message': "应急准备不足且风险较高。建议完善应急预案，以备不测。",
    },
}


# =============================================================================
# 导出统一配置
# =============================================================================

RISK_CONFIG = {
    'risk_formula': RISK_FORMULA,
    'control_measures': CONTROL_MEASURES,
    'combined_effect': COMBINED_EFFECT,
    'risk_thresholds': RISK_THRESHOLDS,
    'exponential_decay': EXPONENTIAL_DECAY,
    'scenario_defaults': SCENARIO_DEFAULTS,
    'risk_insights': RISK_INSIGHTS,
}
