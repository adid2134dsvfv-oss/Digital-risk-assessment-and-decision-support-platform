"""
工业安全风险管控沙盒模拟器 - 核心风险计算模型（重构版 v5.0）

================================================================================
理论依据与标准引用
================================================================================
本模型严格遵循以下工业安全标准与理论：

1. **风险计算基础公式**（风险分级管控PPT）
   风险值(R) = 可能性(L) × 严重性(S)

2. **管控措施优先级**（DB4403/T 5-2024 深圳地方标准）
   优先级顺序：技术与工程措施 > 人员素养与系统管理措施 > 个体防护与应急管理措施
   - 工程控制：边际效应初期最高，可管控80%以上风险
   - 培训与管理：次之，通过减少人因失误降低频率
   - 应急准备：主要影响后果严重度，对发生频率影响有限

3. **风险等级判定**（DB6101/T 3132-2022 西安地方标准）
   - 极高风险（红）：R > 320
   - 高风险（橙）：160 < R ≤ 320
   - 中等风险（黄）：70 < R ≤ 160
   - 低风险（蓝）：R ≤ 70

4. **非线性响应特性**（工业安全工程实践）
   投入与风险降低呈指数衰减关系：
   - 初期投入：解决明显隐患，效果显著
   - 后期投入：攻坚深层风险，边际效益递减

================================================================================
模型架构说明
================================================================================
- 可能性(L)降低：由工程控制、培训、检查维护共同作用
- 严重性(S)降低：主要由应急准备措施影响
- 工程控制上限：85%（依据"工程控制能管控80%以上风险"）
- 综合频率降低上限：95%（考虑多重防护层叠加效应）

作者: AI Assistant
版本: 5.0.0
"""

import math
import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from functools import lru_cache
import hashlib
import json


@dataclass
class RiskMetrics:
    """
    风险指标数据类
    
    Attributes:
        risk_score: 综合风险评分 (R = L × S)
        current_frequency: 当前危险频率 (次/年)
        current_consequence: 当前后果严重程度 (万元)
        annual_loss_expectancy: 年度损失期望 (万元/年)
        risk_level: 风险等级标签（极高/高/中/低）
        risk_color: 风险等级颜色代码
        
        # 各项降低率
        freq_reduction_eng: 工程控制对频率的降低率
        freq_reduction_mgt: 管理措施对频率的降低率
        total_freq_reduction: 总频率降低率
        conseq_reduction_emerg: 应急措施对后果的降低率
        
        # 原始值（用于对比）
        base_frequency: 基础危险频率
        base_consequence: 基础后果
        initial_risk: 初始风险值
    """
    risk_score: float = 0.0
    current_frequency: float = 0.0
    current_consequence: float = 0.0
    annual_loss_expectancy: float = 0.0
    risk_level: str = ""
    risk_color: str = ""
    
    freq_reduction_eng: float = 0.0
    freq_reduction_mgt: float = 0.0
    total_freq_reduction: float = 0.0
    conseq_reduction_emerg: float = 0.0
    
    base_frequency: float = 0.0
    base_consequence: float = 0.0
    initial_risk: float = 0.0


class RiskSimulator:
    """
    工业安全风险模拟器核心类（基于标准的风险评估模型）
    
    严格遵循DB4403/T 5-2024措施优先级和DB6101/T 3132-2022风险等级标准，
    采用指数衰减模型描述投入与风险降低的非线性关系。
    
    Attributes:
        config: 场景配置字典
        base_hazard_frequency: 基础危险频率（次/年）
        base_consequence: 基础后果严重程度（万元）
        initial_risk: 初始风险值（未经任何管控）
        
        # 当前控制措施投入比例（0-1归一化）
        engineering_ratio: 工程控制投入占比
        training_ratio: 培训投入占比
        inspection_ratio: 检查维护投入占比
        emergency_ratio: 应急准备投入占比
    """
    
    # 模型常量定义（依据知识库标准）
    # 依据DB4403/T 5-2024：工程控制能管控80%以上风险，模型取上限85%
    MAX_ENG_REDUCTION = 0.85
    
    # 综合频率降低上限（考虑多重防护层叠加效应）
    MAX_TOTAL_FREQ_REDUCTION = 0.95
    
    # 管理措施（培训+检查）对频率的最大降低率
    MAX_MGT_REDUCTION = 0.40
    
    # 应急准备对后果的最大降低率
    MAX_EMERG_REDUCTION = 0.50
    
    # 风险等级阈值（依据DB6101/T 3132-2022）
    RISK_THRESHOLD_CRITICAL = 320  # 极高风险
    RISK_THRESHOLD_HIGH = 160      # 高风险
    RISK_THRESHOLD_MEDIUM = 70     # 中等风险
    
    def __init__(self, config: Dict):
        """
        初始化风险模拟器
        
        Args:
            config: 场景配置字典，必须包含：
                - name: 场景名称
                - base_hazard_frequency: 基础危险频率（次/年）
                - base_consequence: 基础后果严重程度（万元）
                - risk_categories: 风险类别列表（用于雷达图）
                
        Example:
            >>> config = {
            ...     'name': '机加工车间',
            ...     'base_hazard_frequency': 5.0,  # 每年5次危险事件
            ...     'base_consequence': 100,        # 每次100万元损失
            ...     'risk_categories': [...]
            ... }
            >>> simulator = RiskSimulator(config)
        """
        self.config = config
        
        # 从配置中提取基础参数
        self.base_hazard_frequency = config.get('base_hazard_frequency', 1.0)
        self.base_consequence = config.get('base_consequence', 100.0)
        self.risk_categories = config.get('risk_categories', [])
        
        # 计算初始风险值（R = L × S）
        # 依据风险分级管控PPT：风险值 = 可能性 × 严重性
        self.initial_risk = self.base_hazard_frequency * self.base_consequence
        
        # 控制措施投入比例（归一化到0-1）
        self.engineering_ratio = 0.0
        self.training_ratio = 0.0
        self.inspection_ratio = 0.0
        self.emergency_ratio = 0.0
        
        # 计算中间结果缓存
        self._cached_metrics = None
    
    def update_controls(self, 
                       engineering_ratio: float,
                       training_ratio: float,
                       inspection_ratio: float,
                       emergency_ratio: float) -> None:
        """
        更新控制措施投入比例
        
        依据DB4403/T 5-2024措施优先级：
        1. 技术与工程措施（最高优先级）
        2. 人员素养与系统管理措施（中等优先级）
        3. 个体防护与应急管理措施（针对后果）
        
        Args:
            engineering_ratio: 工程控制投入占比（0-1）
            training_ratio: 培训投入占比（0-1）
            training_ratio: 检查维护投入占比（0-1）
            emergency_ratio: 应急准备投入占比（0-1）
        
        Note:
            所有参数应在0-1范围内，超出范围的值将被截断
        """
        # 确保所有比例在有效范围内
        self.engineering_ratio = max(0.0, min(1.0, float(engineering_ratio)))
        self.training_ratio = max(0.0, min(1.0, float(training_ratio)))
        self.inspection_ratio = max(0.0, min(1.0, float(inspection_ratio)))
        self.emergency_ratio = max(0.0, min(1.0, float(emergency_ratio)))
        
        # 清除缓存，强制重新计算
        self._cached_metrics = None
    
    def _calculate_frequency_reduction(self) -> Tuple[float, float, float]:
        """
        计算危险频率的降低率
        
        依据DB4403/T 5-2024措施优先级，采用指数衰减模型：
        - 工程控制：初期投入效果显著，后期边际递减
        - 培训与管理：培训为主(70%)，检查为辅(30%)
        
        Returns:
            (工程控制降低率, 管理措施降低率, 总降低率) 元组
        """
        # 工程控制降低频率（指数衰减模型）
        # 公式：0.85 × (1 - e^(-4×投入比))
        # 上限85%，快速响应初期投入
        if self.engineering_ratio > 0:
            freq_reduction_eng = self.MAX_ENG_REDUCTION * (
                1 - math.exp(-4 * self.engineering_ratio)
            )
        else:
            freq_reduction_eng = 0.0
        
        # 培训与管理措施降低频率（指数衰减模型）
        # 公式：0.40 × (1 - e^(-3×(培训×0.7 + 检查×0.3)))
        # 培训权重70%，检查权重30%，上限40%
        mgt_composite = self.training_ratio * 0.7 + self.inspection_ratio * 0.3
        if mgt_composite > 0:
            freq_reduction_mgt = self.MAX_MGT_REDUCTION * (
                1 - math.exp(-3 * mgt_composite)
            )
        else:
            freq_reduction_mgt = 0.0
        
        # 总频率降低率（考虑防护层叠加，但有上限95%）
        # 使用公式：1 - (1-eng)×(1-mgt) 计算联合效应
        combined_reduction = 1 - (1 - freq_reduction_eng) * (1 - freq_reduction_mgt)
        total_freq_reduction = min(self.MAX_TOTAL_FREQ_REDUCTION, combined_reduction)
        
        return freq_reduction_eng, freq_reduction_mgt, total_freq_reduction
    
    def _calculate_consequence_reduction(self) -> float:
        """
        计算后果严重度的降低率
        
        应急准备措施主要影响后果：
        - 应急预案等级
        - 应急演练频次
        - 应急资源配置
        
        Returns:
            后果降低率（0-0.5）
        """
        # 应急准备线性降低后果（最多50%）
        # 公式：0.50 × 投入比
        conseq_reduction_emerg = self.MAX_EMERG_REDUCTION * self.emergency_ratio
        return conseq_reduction_emerg
    
    def _get_cache_key(self) -> str:
        """生成缓存键（基于当前控制参数）"""
        params = {
            'base_freq': self.base_hazard_frequency,
            'base_cons': self.base_consequence,
            'eng': round(self.engineering_ratio, 3),
            'train': round(self.training_ratio, 3),
            'insp': round(self.inspection_ratio, 3),
            'emerg': round(self.emergency_ratio, 3),
        }
        param_str = json.dumps(params, sort_keys=True)
        return hashlib.md5(param_str.encode()).hexdigest()
    
    def calculate_risks(self) -> RiskMetrics:
        """
        计算当前控制措施下的风险指标
        
        采用标准公式：风险值(R) = 可能性(L) × 严重性(S)
        
        Returns:
            RiskMetrics数据类，包含完整的风险指标
        """
        # 检查缓存
        cache_key = self._get_cache_key()
        if hasattr(self, '_cache_key') and self._cache_key == cache_key and self._cached_metrics is not None:
            return self._cached_metrics
        
        # 计算各项降低率
        freq_red_eng, freq_red_mgt, total_freq_red = self._calculate_frequency_reduction()
        conseq_red = self._calculate_consequence_reduction()
        
        # 计算当前危险频率（可能性L）
        # L = 基础频率 × (1 - 总降低率)
        current_frequency = self.base_hazard_frequency * (1 - total_freq_red)
        
        # 计算当前后果严重度（严重性S）
        # S = 基础后果 × (1 - 应急降低率)
        current_consequence = self.base_consequence * (1 - conseq_red)
        
        # 计算风险值（R = L × S）
        risk_score = current_frequency * current_consequence
        
        # 年度损失期望（简化模型：等于风险值）
        annual_loss_expectancy = risk_score
        
        # 风险等级判定（依据DB6101/T 3132-2022）
        if risk_score > self.RISK_THRESHOLD_CRITICAL:
            risk_level = "极高风险"
            risk_color = "#DC2626"  # 红色
        elif risk_score > self.RISK_THRESHOLD_HIGH:
            risk_level = "高风险"
            risk_color = "#EA580C"  # 橙色
        elif risk_score > self.RISK_THRESHOLD_MEDIUM:
            risk_level = "中等风险"
            risk_color = "#CA8A04"  # 黄色
        else:
            risk_level = "低风险"
            risk_color = "#16A34A"  # 绿色
        
        # 创建并返回风险指标对象
        metrics = RiskMetrics(
            risk_score=round(risk_score, 2),
            current_frequency=round(current_frequency, 4),
            current_consequence=round(current_consequence, 2),
            annual_loss_expectancy=round(annual_loss_expectancy, 2),
            risk_level=risk_level,
            risk_color=risk_color,
            freq_reduction_eng=round(freq_red_eng, 4),
            freq_reduction_mgt=round(freq_red_mgt, 4),
            total_freq_reduction=round(total_freq_red, 4),
            conseq_reduction_emerg=round(conseq_red, 4),
            base_frequency=self.base_hazard_frequency,
            base_consequence=self.base_consequence,
            initial_risk=self.initial_risk
        )
        
        # 更新缓存
        self._cache_key = cache_key
        self._cached_metrics = metrics
        return metrics
    
    def get_risk_curve(self, num_points: int = 50) -> pd.DataFrame:
        """
        生成风险-投入曲线数据
        
        模拟工程投入从0%到100%变化时，风险值的指数衰减曲线。
        用于绘制"投入-风险"关系图，展示边际效益递减特性。
        
        Args:
            num_points: 曲线采样点数（默认50）
        
        Returns:
            DataFrame，包含engineering_ratio和risk_score列
        """
        # 生成工程投入比例序列（0到1）
        eng_ratios = np.linspace(0, 1, num_points)
        
        # 保存当前状态
        current_eng = self.engineering_ratio
        current_train = self.training_ratio
        current_insp = self.inspection_ratio
        current_emerg = self.emergency_ratio
        
        # 计算各点的风险值
        results = []
        for eng_ratio in eng_ratios:
            # 临时更新工程投入
            self.engineering_ratio = eng_ratio
            
            # 计算该投入下的风险
            freq_red_eng, freq_red_mgt, total_freq_red = self._calculate_frequency_reduction()
            conseq_red = self._calculate_consequence_reduction()
            
            current_freq = self.base_hazard_frequency * (1 - total_freq_red)
            current_conseq = self.base_consequence * (1 - conseq_red)
            risk_score = current_freq * current_conseq
            
            results.append({
                'engineering_ratio': eng_ratio,
                'engineering_percent': eng_ratio * 100,
                'risk_score': risk_score,
                'current_frequency': current_freq,
                'freq_reduction_eng': freq_red_eng,
                'total_freq_reduction': total_freq_red
            })
        
        # 恢复原始状态
        self.engineering_ratio = current_eng
        self.training_ratio = current_train
        self.inspection_ratio = current_insp
        self.emergency_ratio = current_emerg
        self._cached_metrics = None
        
        return pd.DataFrame(results)
    
    def get_3d_surface_data(self, grid_size: int = 20) -> pd.DataFrame:
        """
        生成3D曲面图数据
        
        创建工程投入比(X轴)和培训投入比(Y轴)对风险值(Z轴)的联合效应网格。
        用于3D可视化展示两种主要措施的交互作用。
        
        Args:
            grid_size: 网格大小（默认20×20）
        
        Returns:
            DataFrame，包含x(工程比)、y(培训比)、z(风险值)列
        """
        # 保存当前状态
        current_eng = self.engineering_ratio
        current_train = self.training_ratio
        current_insp = self.inspection_ratio
        current_emerg = self.emergency_ratio
        
        # 生成网格
        eng_range = np.linspace(0, 1, grid_size)
        train_range = np.linspace(0, 1, grid_size)
        
        data = []
        for eng in eng_range:
            for train in train_range:
                # 临时设置投入比例
                self.engineering_ratio = eng
                self.training_ratio = train
                # 保持检查与培训同步（简化模型）
                self.inspection_ratio = train * 0.5
                self.emergency_ratio = 0.3  # 固定中等应急水平
                
                # 计算风险
                freq_red_eng, freq_red_mgt, total_freq_red = self._calculate_frequency_reduction()
                conseq_red = self._calculate_consequence_reduction()
                
                current_freq = self.base_hazard_frequency * (1 - total_freq_red)
                current_conseq = self.base_consequence * (1 - conseq_red)
                risk_score = current_freq * current_conseq
                
                data.append({
                    'engineering_ratio': eng,
                    'training_ratio': train,
                    'risk_score': risk_score,
                    'engineering_percent': eng * 100,
                    'training_percent': train * 100
                })
        
        # 恢复原始状态
        self.engineering_ratio = current_eng
        self.training_ratio = current_train
        self.inspection_ratio = current_insp
        self.emergency_ratio = current_emerg
        self._cached_metrics = None
        
        return pd.DataFrame(data)
    
    def get_radar_data(self) -> Dict:
        """
        获取风险雷达图数据
        
        返回各类风险（机械伤害、火灾爆炸等）的基础值和当前值，
        用于在雷达图中直观展示多维风险分布。
        
        Returns:
            包含categories、base_values、current_values的字典
        """
        # 获取风险类别
        if not self.risk_categories:
            # 使用默认类别
            categories = ['机械伤害', '火灾爆炸', '中毒窒息', '高处坠落', '触电事故']
            base_values = [7.0, 6.0, 5.0, 4.5, 5.5]
            weights = [0.3, 0.25, 0.2, 0.15, 0.1]
        else:
            categories = [cat['name'] for cat in self.risk_categories]
            base_values = [cat.get('base_risk', 5.0) for cat in self.risk_categories]
            weights = [cat.get('weight', 0.2) for cat in self.risk_categories]
        
        # 计算当前风险值（应用控制措施后的降低）
        metrics = self.calculate_risks()
        total_reduction = metrics.total_freq_reduction
        conseq_reduction = metrics.conseq_reduction_emerg
        
        # 综合降低效果 = 频率降低 × 0.7 + 后果降低 × 0.3
        combined_effect = total_reduction * 0.7 + conseq_reduction * 0.3
        
        current_values = []
        reduction_rates = []
        
        for base_val, weight in zip(base_values, weights):
            # 不同风险类别对控制措施的敏感度不同
            # 高权重类别对措施更敏感
            effective_reduction = combined_effect * (0.8 + weight * 0.4)
            current_val = base_val * (1 - effective_reduction)
            current_val = max(1.0, current_val)  # 设置下限
            
            reduction_rate = (base_val - current_val) / base_val * 100
            
            current_values.append(round(current_val, 2))
            reduction_rates.append(round(reduction_rate, 2))
        
        return {
            'categories': categories,
            'base_values': base_values,
            'current_values': current_values,
            'reduction_rates': reduction_rates
        }
    
    def get_sensitivity_analysis(self) -> Dict:
        """
        敏感性分析 - 评估各管控措施对风险的影响程度
        
        通过单独变化每个管控措施参数（保持其他不变），
        计算其对风险评分的边际影响，识别最有效的投入方向。
        
        Returns:
            包含参数名称、标签、敏感性得分的字典
        """
        # 保存当前状态
        current_state = {
            'eng': self.engineering_ratio,
            'train': self.training_ratio,
            'insp': self.inspection_ratio,
            'emerg': self.emergency_ratio
        }
        
        # 获取当前风险作为基准
        baseline_metrics = self.calculate_risks()
        baseline_risk = baseline_metrics.risk_score
        
        sensitivities = {}
        
        # 1. 工程控制投入的敏感性（0 -> 100%）
        self.engineering_ratio = 1.0
        risk = self.calculate_risks().risk_score
        sensitivities['engineering_ratio'] = baseline_risk - risk
        
        # 2. 培训投入的敏感性（0 -> 100%）
        self.engineering_ratio = current_state['eng']
        self.training_ratio = 1.0
        risk = self.calculate_risks().risk_score
        sensitivities['training_ratio'] = baseline_risk - risk
        
        # 3. 检查维护的敏感性（0 -> 100%）
        self.training_ratio = current_state['train']
        self.inspection_ratio = 1.0
        risk = self.calculate_risks().risk_score
        sensitivities['inspection_ratio'] = baseline_risk - risk
        
        # 4. 应急准备的敏感性（0 -> 100%）
        self.inspection_ratio = current_state['insp']
        self.emergency_ratio = 1.0
        risk = self.calculate_risks().risk_score
        sensitivities['emergency_ratio'] = baseline_risk - risk
        
        # 恢复原始状态
        self.engineering_ratio = current_state['eng']
        self.training_ratio = current_state['train']
        self.inspection_ratio = current_state['insp']
        self.emergency_ratio = current_state['emerg']
        self._cached_metrics = None
        
        # 排序
        sorted_sens = sorted(
            sensitivities.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        return {
            'parameter_names': list(sensitivities.keys()),
            'parameter_labels': [
                '工程控制投入',
                '培训投入',
                '检查维护投入',
                '应急准备投入'
            ],
            'sensitivity_scores': list(sensitivities.values()),
            'effectiveness_ranking': sorted_sens
        }
    
    def get_optimization_suggestion(self) -> Dict:
        """
        获取优化建议
        
        基于当前风险水平和投入情况，生成针对性的管控优化建议。
        
        Returns:
            包含建议列表、最有效措施、潜在风险降低值的字典
        """
        metrics = self.calculate_risks()
        sens = self.get_sensitivity_analysis()
        
        suggestions = []
        
        # 根据风险等级给出建议
        if metrics.risk_score > self.RISK_THRESHOLD_HIGH:
            suggestions.append({
                'priority': '高',
                'category': '总体风险',
                'message': f"当前为{metrics.risk_level}，建议立即增加安全投入",
                'action': '优先实施成本效益最高的管控措施'
            })
        
        # 根据各项管控效果给出具体建议
        if metrics.freq_reduction_eng < 0.5:
            suggestions.append({
                'priority': '高',
                'category': '工程控制',
                'message': f"工程控制降低率仅{metrics.freq_reduction_eng*100:.1f}%，建议增加工程投入",
                'action': '增设防护装置、改进工艺设备'
            })
        
        if metrics.freq_reduction_mgt < 0.2:
            suggestions.append({
                'priority': '中',
                'category': '培训管理',
                'message': f"管理措施降低率{metrics.freq_reduction_mgt*100:.1f}%偏低",
                'action': '加强人员培训，完善检查制度'
            })
        
        if metrics.conseq_reduction_emerg < 0.3:
            suggestions.append({
                'priority': '低',
                'category': '应急准备',
                'message': f"应急准备降低率{metrics.conseq_reduction_emerg*100:.1f}%",
                'action': '完善应急预案，定期演练'
            })
        
        # 找出最有效的投入方向
        most_effective = sens['effectiveness_ranking'][0]
        param_names = {
            'engineering_ratio': '工程控制投入',
            'training_ratio': '培训投入',
            'inspection_ratio': '检查维护投入',
            'emergency_ratio': '应急准备投入'
        }
        
        return {
            'suggestions': suggestions,
            'most_effective_measure': param_names.get(most_effective[0], most_effective[0]),
            'potential_risk_reduction': round(most_effective[1], 2),
            'current_risk_score': metrics.risk_score
        }
