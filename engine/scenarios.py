"""
工业安全风险管控沙盒模拟器 - 预设工厂场景定义（适配v4.0模型）

================================================================================
模型适配说明
================================================================================
本文件已适配RiskSimulator v4.0版本，采用新的风险计算参数体系：

旧参数（v3.0及之前）:
    - base_severity: 基础严重性
    - base_probability: 基础概率
    - base_protection: 初始防护有效率
    
新参数（v4.0）:
    - base_hazard_frequency: 基础危险频率（次/年）- 对应可能性(L)
    - base_consequence: 基础后果严重程度（万元）- 对应严重性(S)
    
风险计算公式（依据风险分级管控PPT）:
    风险值(R) = 基础危险频率(L) × 基础后果(S)

================================================================================
场景设计原则
================================================================================
1. **机加工车间**：中等频率，中等后果，综合风险适中
2. **小型化学品储存间**：低频率，高后果，后果严重性突出
3. **装配线**：中等频率，低后果，管理措施效果更明显

作者: AI Assistant
版本: 4.0.0
"""

from typing import Dict, List, Any


# 预设场景配置字典
SCENARIOS: Dict[str, Dict[str, Any]] = {

    # ============================================
    # 场景1: 机加工车间
    # ============================================
    '机加工车间': {
        'name': '机加工车间',
        'description': '机加工车间配备数控车床、铣床、磨床等设备，主要风险为机械伤害。典型控制措施包括：机床安全防护罩安装、定期维护保养、员工安全操作规程培训、佩戴防护装备等。',
        
        # 基础风险参数（依据R=L×S公式）
        'base_hazard_frequency': 5.0,      # 基础危险频率：每年约5次危险事件
        'base_consequence': 80.0,           # 基础后果：每次事故平均80万元损失
                                           # 初始风险值 = 5 × 80 = 400（极高风险）
        
        # 风险类别定义（用于雷达图展示）
        'risk_categories': [
            {
                'name': '机械伤害',
                'base_risk': 8.5,
                'weight': 0.40,
                'description': '旋转设备卷入、切削工具割伤'
            },
            {
                'name': '物体打击',
                'base_risk': 5.5,
                'weight': 0.20,
                'description': '工件飞溅、工具掉落'
            },
            {
                'name': '触电事故',
                'base_risk': 4.5,
                'weight': 0.15,
                'description': '设备漏电、线路老化'
            },
            {
                'name': '噪声危害',
                'base_risk': 5.0,
                'weight': 0.15,
                'description': '长期噪声暴露'
            },
            {
                'name': '切屑灼伤',
                'base_risk': 4.0,
                'weight': 0.10,
                'description': '高温切屑飞溅'
            }
        ],
        
        # 行业属性
        'industry_type': '机械制造',
        'employee_count': 45,
        'asset_value': 5000000,  # 500万元资产
        
        # 默认控制措施投入比例（归一化0-1）
        'default_controls': {
            'engineering_ratio': 0.3,    # 30%工程投入
            'training_ratio': 0.5,       # 50%培训投入
            'inspection_ratio': 0.4,     # 40%检查投入
            'emergency_ratio': 0.4       # 40%应急投入
        }
    },

    # ============================================
    # 场景2: 小型化学品储存间
    # ============================================
    '小型化学品储存间': {
        'name': '小型化学品储存间',
        'description': '储存易燃液体、有毒化学品的小型仓库，主要风险为火灾和中毒。典型控制措施包括：防爆通风系统、泄漏检测报警、防火分隔设施、MSDS安全数据管理、应急洗眼器配置等。',
        
        # 基础风险参数（低频率×高后果=高风险特征）
        'base_hazard_frequency': 1.0,      # 基础危险频率：每年约1次（发生概率低）
        'base_consequence': 400.0,          # 基础后果：每次事故400万元（后果严重）
                                           # 初始风险值 = 1 × 400 = 400（极高风险）
        
        'risk_categories': [
            {
                'name': '火灾爆炸',
                'base_risk': 9.0,
                'weight': 0.35,
                'description': '易燃化学品泄漏引发火灾'
            },
            {
                'name': '中毒窒息',
                'base_risk': 8.0,
                'weight': 0.30,
                'description': '有毒化学品泄漏中毒'
            },
            {
                'name': '化学灼伤',
                'base_risk': 6.0,
                'weight': 0.15,
                'description': '腐蚀性化学品接触'
            },
            {
                'name': '环境污染',
                'base_risk': 5.0,
                'weight': 0.10,
                'description': '泄漏污染土壤水源'
            },
            {
                'name': '人员疏散',
                'base_risk': 4.0,
                'weight': 0.10,
                'description': '紧急情况疏散困难'
            }
        ],
        
        'industry_type': '化工仓储',
        'employee_count': 8,
        'asset_value': 8000000,  # 800万元资产
        
        'default_controls': {
            'engineering_ratio': 0.5,    # 50%工程投入（工程控制优先）
            'training_ratio': 0.6,       # 60%培训投入
            'inspection_ratio': 0.5,     # 50%检查投入
            'emergency_ratio': 0.6       # 60%应急投入（应急对后果更重要）
        }
    },

    # ============================================
    # 场景3: 装配线
    # ============================================
    '装配线': {
        'name': '装配线',
        'description': '自动化产品装配生产线，涉及人工与自动化设备协同作业，风险类型较为综合。典型控制措施包括：安全光栅防护、机械臂协作区域隔离、人体工学工作站设计、ANDON急停系统等。',
        
        # 基础风险参数（中等频率×低后果=中等风险特征）
        'base_hazard_frequency': 8.0,      # 基础危险频率：每年约8次（作业频繁）
        'base_consequence': 25.0,           # 基础后果：每次事故25万元（后果较轻）
                                           # 初始风险值 = 8 × 25 = 200（高风险）
        
        'risk_categories': [
            {
                'name': '机械伤害',
                'base_risk': 6.0,
                'weight': 0.25,
                'description': '自动化设备夹伤、碰撞'
            },
            {
                'name': '人机协作',
                'base_risk': 5.5,
                'weight': 0.20,
                'description': '人与机械臂协同作业风险'
            },
            {
                'name': '重复性劳损',
                'base_risk': 6.5,
                'weight': 0.20,
                'description': '长期重复动作导致职业病'
            },
            {
                'name': '物料搬运',
                'base_risk': 4.5,
                'weight': 0.15,
                'description': '物料搬运腰部损伤'
            },
            {
                'name': '设备故障',
                'base_risk': 4.0,
                'weight': 0.10,
                'description': '生产线停机次生风险'
            },
            {
                'name': '火灾事故',
                'base_risk': 3.5,
                'weight': 0.10,
                'description': '电气线路火灾'
            }
        ],
        
        'industry_type': '装配制造',
        'employee_count': 60,
        'asset_value': 3000000,  # 300万元资产
        
        'default_controls': {
            'engineering_ratio': 0.4,    # 40%工程投入
            'training_ratio': 0.4,       # 40%培训投入
            'inspection_ratio': 0.3,     # 30%检查投入
            'emergency_ratio': 0.3       # 30%应急投入
        }
    }
}


def get_scenario_names() -> List[str]:
    """
    获取所有可用场景名称列表
    
    Returns:
        List[str]: 场景名称列表
    
    Example:
        >>> names = get_scenario_names()
        >>> print(names)
        ['机加工车间', '小型化学品储存间', '装配线']
    """
    return list(SCENARIOS.keys())


def get_scenario_config(scenario_name: str) -> Dict[str, Any]:
    """
    获取指定场景的详细配置
    
    Args:
        scenario_name: 场景名称
    
    Returns:
        场景配置字典
    
    Raises:
        ValueError: 如果场景名称不存在
    
    Example:
        >>> config = get_scenario_config('机加工车间')
        >>> print(config['base_hazard_frequency'])
        5.0
    """
    if scenario_name not in SCENARIOS:
        available = ', '.join(SCENARIOS.keys())
        raise ValueError(f"场景 '{scenario_name}' 不存在。可用场景: {available}")
    return SCENARIOS[scenario_name].copy()


def get_scenario_description(scenario_name: str) -> str:
    """
    获取场景描述信息
    
    Args:
        scenario_name: 场景名称
    
    Returns:
        场景描述文本
    """
    config = get_scenario_config(scenario_name)
    return config.get('description', '暂无描述')


def get_initial_risk_summary(scenario_name: str) -> Dict[str, float]:
    """
    获取场景的初始风险汇总
    
    计算并返回场景的初始风险值（未采取任何管控措施时）
    
    Args:
        scenario_name: 场景名称
    
    Returns:
        包含initial_risk、base_frequency、base_consequence的字典
    """
    config = get_scenario_config(scenario_name)
    freq = config.get('base_hazard_frequency', 1.0)
    conseq = config.get('base_consequence', 100.0)
    
    return {
        'initial_risk': freq * conseq,
        'base_frequency': freq,
        'base_consequence': conseq
    }


# 场景复杂度分级（用于快速筛选）
SCENARIO_COMPLEXITY = {
    '简单': ['装配线'],
    '中等': ['机加工车间'],
    '复杂': ['小型化学品储存间']
}


def get_scenarios_by_complexity(level: str) -> List[str]:
    """
    按复杂度级别获取场景
    
    Args:
        level: 复杂度级别 ('简单', '中等', '复杂')
    
    Returns:
        场景名称列表
    """
    return SCENARIO_COMPLEXITY.get(level, [])
