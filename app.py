"""
工业安全风险管控沙盒模拟器 v8.0 - 赛博朋克版

================================================================================
核心特性
================================================================================
- 赛博朋克未来风格UI：霓虹灯效果、渐变、发光、玻璃态
- 3D风险地形曲面图：可360度旋转，立体展示工程/培训联合效应
- 动态交互式热力图：霓虹色彩，悬停显示详细数据
- 双轴投入-风险曲线：发光效果，动态标记
- 风险洞察系统：基于DB4403/T 5-2024的智能建议
- 场景保存/加载：支持用户自定义场景管理

================================================================================
技术架构
================================================================================
- 可视化层：visualization/plots.py（Plotly高级图表，赛博朋克风格）
- 模型层：engine/models.py（RiskSimulator风险评估）
- 配置层：config/（赛博朋克UI配置）
- 控制层：Streamlit Session State管理

================================================================================
标准依据
================================================================================
- DB4403/T 5-2024: 深圳市安全生产分级管控实施指南
- DB6101/T 3132-2022: 西安市风险分级管控规范
- R=L×S: 风险分级管控基础理论

作者: AI Assistant
版本: 8.0.0 - Cyberpunk Edition
"""

import streamlit as st
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import random
import json

# 导入核心模块
from engine import RiskSimulator, get_scenario_names, get_scenario_config
from visualization.plots import (
    plot_3d_risk_surface,
    plot_interactive_heatmap,
    plot_investment_risk_curves,
    VISUALIZATION_CONFIG
)
from config import (
    COLORS, RISK_LEVELS, FONTS, LAYOUT, PAGE_CONFIG, get_css_template,
    RISK_THRESHOLDS, RISK_INSIGHTS, get_risk_level_info,
    CONTROL_MEASURES
)

# =============================================================================
# 页面配置与样式
# =============================================================================
st.set_page_config(**PAGE_CONFIG)

# 注入赛博朋克CSS样式
st.markdown(get_css_template(), unsafe_allow_html=True)

# =============================================================================
# Session State初始化
# =============================================================================
def init_session_state():
    """初始化应用状态"""
    if 'initialized' not in st.session_state:
        default_config = get_scenario_config('机加工车间')
        st.session_state.simulator = RiskSimulator(default_config)
        st.session_state.config = default_config
        st.session_state.current_scenario = '机加工车间'
        
        # 控制参数
        defaults = default_config['default_controls']
        st.session_state.engineering_ratio = defaults['engineering_ratio']
        st.session_state.training_ratio = defaults['training_ratio']
        st.session_state.inspection_ratio = defaults['inspection_ratio']
        st.session_state.emergency_ratio = defaults['emergency_ratio']
        
        # 随机事件状态
        st.session_state.event_active = False
        st.session_state.event_end_time = None
        st.session_state.event_description = ""
        st.session_state.risk_multiplier = 1.0
        
        # 用户保存的场景
        if 'saved_scenarios' not in st.session_state:
            st.session_state.saved_scenarios = {}
        
        st.session_state.initialized = True


init_session_state()


# =============================================================================
# 风险洞察生成函数
# =============================================================================
def generate_risk_insight(risk_score: float, eng_ratio: float, 
                         train_ratio: float, emerg_ratio: float) -> dict:
    """基于当前风险状态生成智能洞察"""
    risk_level_info = get_risk_level_info(risk_score)
    level_key = ['low', 'medium', 'high', 'critical'][risk_level_info['level'] - 1]
    
    base_insight = RISK_INSIGHTS.get(level_key, {})
    insights = []
    
    # 1. 风险等级洞察
    if risk_score > RISK_THRESHOLDS['high']['max_score']:
        insights.append({
            'icon': '🔴',
            'title': '极高风险警报',
            'content': f"当前风险值 **{risk_score:.1f}** 已超过高风险阈值({RISK_THRESHOLDS['high']['max_score']})，建议立即停止相关作业。",
            'priority': 'critical'
        })
    elif risk_score > RISK_THRESHOLDS['medium']['max_score']:
        insights.append({
            'icon': '🟠',
            'title': '高风险警示',
            'content': f"当前风险值 **{risk_score:.1f}** 处于高风险区间，必须制定整改计划。",
            'priority': 'high'
        })
    elif risk_score > RISK_THRESHOLDS['low']['max_score']:
        insights.append({
            'icon': '🟡',
            'title': '中风险提示',
            'content': f"当前风险值 **{risk_score:.1f}** 处于中风险区间，需要持续关注。",
            'priority': 'medium'
        })
    else:
        insights.append({
            'icon': '🟢',
            'title': '低风险状态',
            'content': f"当前风险值 **{risk_score:.1f}** 处于可控范围，保持现有措施即可。",
            'priority': 'low'
        })
    
    # 2. 工程控制洞察
    if eng_ratio < 0.3:
        insights.append({
            'icon': '🏗️',
            'title': '工程控制不足',
            'content': f"工程控制投入仅 **{eng_ratio*100:.0f}%**。依据DB4403/T 5-2024，工程控制是最高效的措施，建议优先增加。",
            'priority': 'high'
        })
    elif eng_ratio < 0.5:
        insights.append({
            'icon': '⚙️',
            'title': '工程控制可优化',
            'content': f"工程控制投入 **{eng_ratio*100:.0f}%** 处于中等水平，提升至50%以上可获得更显著的风险削减效果。",
            'priority': 'medium'
        })
    
    # 3. 培训投入洞察
    if train_ratio < 0.3:
        insights.append({
            'icon': '📚',
            'title': '培训投入不足',
            'content': f"培训投入仅 **{train_ratio*100:.0f}%**。人员素养是系统安全的重要保障，建议加强培训。",
            'priority': 'medium'
        })
    
    # 4. 应急准备洞察
    if emerg_ratio < 0.2 and risk_score > RISK_THRESHOLDS['medium']['max_score']:
        insights.append({
            'icon': '🚑',
            'title': '应急准备不足',
            'content': f"应急准备仅 **{emerg_ratio*100:.0f}%** 且当前风险较高。建议完善应急预案。",
            'priority': 'medium'
        })
    
    return {
        'level': level_key,
        'title': base_insight.get('title', ''),
        'insights': insights,
        'priority_action': base_insight.get('priority_action', '')
    }


# =============================================================================
# 场景保存/加载函数
# =============================================================================
def save_current_scenario(name: str):
    """保存当前参数组合为命名场景"""
    scenario_data = {
        'name': name,
        'base_scenario': st.session_state.current_scenario,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M'),
        'parameters': {
            'engineering_ratio': st.session_state.engineering_ratio,
            'training_ratio': st.session_state.training_ratio,
            'inspection_ratio': st.session_state.inspection_ratio,
            'emergency_ratio': st.session_state.emergency_ratio,
        },
        'config_snapshot': {
            'base_hazard_frequency': st.session_state.config.get('base_hazard_frequency'),
            'base_consequence': st.session_state.config.get('base_consequence'),
        }
    }
    st.session_state.saved_scenarios[name] = scenario_data
    return True


def load_scenario(name: str):
    """加载保存的场景"""
    if name not in st.session_state.saved_scenarios:
        return False
    
    scenario = st.session_state.saved_scenarios[name]
    params = scenario['parameters']
    
    st.session_state.engineering_ratio = params['engineering_ratio']
    st.session_state.training_ratio = params['training_ratio']
    st.session_state.inspection_ratio = params['inspection_ratio']
    st.session_state.emergency_ratio = params['emergency_ratio']
    
    st.session_state.simulator.update_controls(
        params['engineering_ratio'],
        params['training_ratio'],
        params['inspection_ratio'],
        params['emergency_ratio']
    )
    
    return True


def delete_scenario(name: str):
    """删除保存的场景"""
    if name in st.session_state.saved_scenarios:
        del st.session_state.saved_scenarios[name]
        return True
    return False


# =============================================================================
# 侧边栏控制面板
# =============================================================================
def render_sidebar():
    """渲染赛博朋克风格侧边栏"""
    with st.sidebar:
        # Logo - 赛博朋克风格
        st.markdown("""
        <div style="text-align: center; padding: 1.5rem 0;">
            <div style="font-size: 3.5rem; text-shadow: 0 0 30px #00f5ff, 0 0 60px rgba(0,245,255,0.5);">🔮</div>
            <div class="sidebar-title" style="margin-top: 0.5rem;">
                CYBER RISK<br>CONTROL
            </div>
            <div class="sidebar-subtitle">
                赛博朋克风险管控系统 v8.0
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<hr>", unsafe_allow_html=True)
        
        # 场景选择 - 赛博朋克风格
        st.markdown("<p style='color: #00f5ff; font-family: Orbitron; font-weight: 600; letter-spacing: 2px;'>◆ SELECT SCENARIO</p>", unsafe_allow_html=True)
        
        scenarios = get_scenario_names()
        selected = st.selectbox(
            "选择场景", 
            scenarios, 
            index=scenarios.index(st.session_state.current_scenario),
            label_visibility="collapsed"
        )
        
        if selected != st.session_state.current_scenario:
            st.session_state.current_scenario = selected
            st.session_state.config = get_scenario_config(selected)
            st.session_state.simulator = RiskSimulator(st.session_state.config)
            defaults = st.session_state.config['default_controls']
            st.session_state.engineering_ratio = defaults['engineering_ratio']
            st.session_state.training_ratio = defaults['training_ratio']
            st.session_state.inspection_ratio = defaults['inspection_ratio']
            st.session_state.emergency_ratio = defaults['emergency_ratio']
            st.rerun()
        
        # 场景信息
        with st.expander("📋 SCENARIO DATA"):
            cfg = st.session_state.config
            initial_risk = cfg['base_hazard_frequency'] * cfg['base_consequence']
            st.markdown(f"""
            <div style="background: rgba(0,245,255,0.05); border-left: 3px solid #00f5ff; padding: 1rem; border-radius: 8px;">
                <div style="font-family: Orbitron; color: #00f5ff; font-size: 1.1rem; margin-bottom: 0.5rem;">{cfg['name']}</div>
                <div style="color: #64748b; font-size: 0.85rem; margin-bottom: 1rem;">{cfg['description'][:60]}...</div>
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 0.75rem;">
                    <div style="background: rgba(5,5,8,0.8); padding: 0.75rem; border-radius: 8px; text-align: center; border: 1px solid rgba(0,245,255,0.2);">
                        <div style="color: #64748b; font-size: 0.7rem; font-family: Rajdhani;">初始风险</div>
                        <div style="color: #00f5ff; font-weight: 700; font-family: Orbitron; font-size: 1.2rem;">{initial_risk:.0f}</div>
                    </div>
                    <div style="background: rgba(5,5,8,0.8); padding: 0.75rem; border-radius: 8px; text-align: center; border: 1px solid rgba(255,0,255,0.2);">
                        <div style="color: #64748b; font-size: 0.7rem; font-family: Rajdhani;">频率</div>
                        <div style="color: #ff00ff; font-weight: 700; font-family: Orbitron; font-size: 1.2rem;">{cfg['base_hazard_frequency']:.1f}/年</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<hr>", unsafe_allow_html=True)
        
        # 控制滑块 - 霓虹效果
        st.markdown("<p style='color: #ff00ff; font-family: Orbitron; font-weight: 600; letter-spacing: 2px;'>◆ CONTROLS</p>", unsafe_allow_html=True)
        
        # 滑块 - 不使用key，让Streamlit自动管理状态
        eng = st.slider(
            "工程控制 (%)", 
            0, 100, 
            int(st.session_state.engineering_ratio * 100), 
            5,
            help="直接降低危险发生概率，效果最强"
        ) / 100
        
        train = st.slider(
            "培训投入 (%)", 
            0, 100,
            int(st.session_state.training_ratio * 100), 
            5,
            help="减少人为失误"
        ) / 100
        
        inspect = st.slider(
            "检查维护 (%)", 
            0, 100,
            int(st.session_state.inspection_ratio * 100), 
            5,
            help="及时发现隐患"
        ) / 100
        
        emerg = st.slider(
            "应急准备 (%)", 
            0, 100,
            int(st.session_state.emergency_ratio * 100), 
            5,
            help="降低事故后果严重度"
        ) / 100
        
        # 立即更新模拟器状态
        st.session_state.engineering_ratio = eng
        st.session_state.training_ratio = train
        st.session_state.inspection_ratio = inspect
        st.session_state.emergency_ratio = emerg
        st.session_state.simulator.update_controls(eng, train, inspect, emerg)
        
        st.markdown("<hr>", unsafe_allow_html=True)
        
        # 风险洞察
        st.markdown("<p style='color: #00f5ff; font-family: Orbitron; font-weight: 600; letter-spacing: 2px;'>◆ INSIGHTS</p>", unsafe_allow_html=True)
        
        with st.expander("查看智能建议", expanded=True):
            metrics = st.session_state.simulator.calculate_risks()
            insight = generate_risk_insight(metrics.risk_score, eng, train, emerg)
            
            priority_order = ['critical', 'high', 'medium', 'low']
            sorted_insights = sorted(
                insight['insights'],
                key=lambda x: priority_order.index(x['priority']) if x['priority'] in priority_order else 99
            )
            
            for item in sorted_insights[:3]:
                priority_colors = {
                    'critical': '#ff0040',
                    'high': '#ff3860',
                    'medium': '#fbbf24',
                    'low': '#00f5ff'
                }
                color = priority_colors.get(item['priority'], '#00f5ff')
                
                st.markdown(f"""
                <div style="
                    background: linear-gradient(135deg, {color}15 0%, {color}08 100%);
                    border-left: 3px solid {color};
                    border-radius: 12px;
                    padding: 1rem;
                    margin-bottom: 0.75rem;
                    box-shadow: 0 0 15px {color}20;
                ">
                    <div style="font-weight: 600; color: {color}; margin-bottom: 0.5rem; font-family: Orbitron; letter-spacing: 1px;">
                        {item['icon']} {item['title']}
                    </div>
                    <div style="font-size: 0.9rem; color: #a0aec0; line-height: 1.5;">
                        {item['content']}
                    </div>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("<hr>", unsafe_allow_html=True)
        
        # 场景管理
        st.markdown("<p style='color: #8b5cf6; font-family: Orbitron; font-weight: 600; letter-spacing: 2px;'>◆ DATA BANK</p>", unsafe_allow_html=True)
        
        with st.expander("保存/加载场景"):
            col_save, col_load = st.columns(2)
            
            with col_save:
                scenario_name = st.text_input("场景名称", placeholder="输入名称...", key="scenario_name")
                if st.button("💾 保存", key="btn_save"):
                    if scenario_name:
                        save_current_scenario(scenario_name)
                        st.success(f"✓ 已保存")
                    else:
                        st.error("请输入名称")
            
            with col_load:
                if st.session_state.saved_scenarios:
                    saved_names = list(st.session_state.saved_scenarios.keys())
                    selected_saved = st.selectbox("选择场景", saved_names, key="select_saved")
                    
                    col_load_btn, col_del_btn = st.columns(2)
                    with col_load_btn:
                        if st.button("📂 加载", key="btn_load"):
                            if load_scenario(selected_saved):
                                st.success("✓ 已加载")
                                st.rerun()
                    with col_del_btn:
                        if st.button("🗑️", key="btn_delete"):
                            if delete_scenario(selected_saved):
                                st.success("✓ 已删除")
                                st.rerun()
                else:
                    st.info("暂无保存的场景")
        
        st.markdown("<hr>", unsafe_allow_html=True)
        
        # 随机事件
        st.markdown("<p style='color: #ff3860; font-family: Orbitron; font-weight: 600; letter-spacing: 2px;'>◆ SIMULATION</p>", unsafe_allow_html=True)
        
        event_descriptions = [
            "设备突发故障，安全防护失效",
            "操作人员违规作业，触发警报",
            "化学品意外泄漏，浓度超标",
            "电气线路短路，引发火情预警",
            "安全联锁装置被人为屏蔽"
        ]
        
        col1, col2 = st.columns([3, 1])
        with col1:
            if st.button("🎲 触发随机事件", key="btn_event"):
                st.session_state.event_active = True
                st.session_state.event_end_time = datetime.now() + timedelta(seconds=10)
                st.session_state.event_description = random.choice(event_descriptions)
                st.session_state.risk_multiplier = random.uniform(1.3, 1.8)
                st.rerun()
        
        with col2:
            if st.button("🔄 重置", key="btn_reset"):
                defaults = st.session_state.config['default_controls']
                st.session_state.engineering_ratio = defaults['engineering_ratio']
                st.session_state.training_ratio = defaults['training_ratio']
                st.session_state.inspection_ratio = defaults['inspection_ratio']
                st.session_state.emergency_ratio = defaults['emergency_ratio']
                st.session_state.event_active = False
                st.session_state.risk_multiplier = 1.0
                st.session_state.simulator.update_controls(**defaults)
                st.rerun()


# =============================================================================
# 主内容区渲染
# =============================================================================
def get_risk_badge(risk_score: float):
    """获取风险徽章样式"""
    if risk_score > 320:
        return "极高风险", "#ff0040", "rgba(255, 0, 64, 0.3)"
    elif risk_score > 160:
        return "高风险", "#ff3860", "rgba(255, 56, 96, 0.25)"
    elif risk_score > 70:
        return "中风险", "#fbbf24", "rgba(251, 191, 36, 0.2)"
    else:
        return "低风险", "#00f5ff", "rgba(0, 245, 255, 0.2)"


def render_metrics_cards(risks):
    """渲染赛博朋克风格指标卡片"""
    # 检查随机事件
    if st.session_state.event_active:
        if datetime.now() > st.session_state.event_end_time:
            st.session_state.event_active = False
            st.session_state.risk_multiplier = 1.0
        else:
            remaining = (st.session_state.event_end_time - datetime.now()).seconds
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, rgba(255,0,64,0.2) 0%, rgba(255,56,96,0.1) 100%); 
                        border: 1px solid #ff0040; border-radius: 12px; padding: 1rem; margin-bottom: 1.5rem;
                        box-shadow: 0 0 20px rgba(255,0,64,0.3);">
                <div style="color: #ff0040; font-family: Orbitron; font-weight: 600;">
                    ⚠️ 风险事件: {st.session_state.event_description} (剩余{remaining}秒)
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    risk_level, risk_color, risk_bg = get_risk_badge(risks.risk_score)
    
    cols = st.columns(4)
    metrics = [
        ("RISK LEVEL", f"{risks.risk_score:.1f}", 
         f"<span style='background: {risk_bg}; color: {risk_color}; padding: 0.4rem 1rem; border-radius: 9999px; font-size: 0.85rem; font-family: Orbitron; border: 1px solid {risk_color}; box-shadow: 0 0 10px {risk_color}40;'>{risk_level}</span>"),
        ("REDUCTION", f"{(1-risks.risk_score/risks.initial_risk)*100:.0f}%", "较初始风险"),
        ("ANNUAL LOSS", f"{risks.annual_loss_expectancy:.1f}", "万元/年"),
        ("TOTAL COST", f"{(st.session_state.engineering_ratio*200+st.session_state.training_ratio*50+st.session_state.inspection_ratio*30+st.session_state.emergency_ratio*40):.0f}", "万元"),
    ]
    
    for col, (label, value, subtext) in zip(cols, metrics):
        with col:
            text_color = risk_color if 'RISK LEVEL' in label else COLORS['text_primary']
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value" style="color: {text_color}; text-shadow: 0 0 20px {text_color}60;">
                    {value}
                </div>
                <div style="color: {COLORS['text_muted']}; font-size: 0.875rem; margin-top: 0.5rem; font-family: Rajdhani;">
                    {subtext}
                </div>
            </div>
            """, unsafe_allow_html=True)


def render_main_content():
    """渲染赛博朋克风格主内容区"""
    simulator = st.session_state.simulator
    base_risks = simulator.calculate_risks()
    
    # 应用随机事件
    if st.session_state.event_active:
        risks = type('Risk', (), {
            'risk_score': base_risks.risk_score * st.session_state.risk_multiplier,
            'risk_color': '#ff0040',
            'annual_loss_expectancy': base_risks.annual_loss_expectancy * st.session_state.risk_multiplier,
            'initial_risk': base_risks.initial_risk,
        })()
    else:
        risks = base_risks
    
    # 赛博朋克标题
    st.markdown("""
    <h1 class='main-title'>
        <span style="background: linear-gradient(135deg, #00f5ff 0%, #8b5cf6 50%, #ff00ff 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
            CYBERPUNK RISK CONTROL
        </span>
    </h1>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <p class='sub-title'>
        赛博朋克风险管控系统 | R=L×S模型 | DB4403/T 5-2024标准
    </p>
    """, unsafe_allow_html=True)
    
    # 指标卡片
    render_metrics_cards(risks)
    
    st.markdown("<div style='height: 2rem;'></div>", unsafe_allow_html=True)
    
    # 第一行：3D曲面图 + 热力图
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        fig_3d = plot_3d_risk_surface(
            simulator,
            st.session_state.engineering_ratio,
            st.session_state.training_ratio
        )
        st.plotly_chart(fig_3d, use_container_width=True, key="chart_3d")
        st.markdown("""
        <div style="text-align: center; color: #00f5ff; font-family: Rajdhani; font-size: 0.9rem; letter-spacing: 2px; margin-top: 0.5rem;">
            ◆ 3D RISK TERRAIN ◆ 可旋转缩放 | 红点标记当前位置
        </div>
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        fig_heatmap = plot_interactive_heatmap(
            simulator,
            st.session_state.engineering_ratio,
            st.session_state.training_ratio
        )
        st.plotly_chart(fig_heatmap, use_container_width=True, key="chart_heatmap")
        st.markdown("""
        <div style="text-align: center; color: #ff00ff; font-family: Rajdhani; font-size: 0.9rem; letter-spacing: 2px; margin-top: 0.5rem;">
            ◆ RISK MATRIX ◆ 悬停查看详细数据 | 白框标记当前位置
        </div>
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    # 第二行：投入-风险曲线
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    fig_curves = plot_investment_risk_curves(
        simulator,
        st.session_state.engineering_ratio,
        st.session_state.training_ratio
    )
    st.plotly_chart(fig_curves, use_container_width=True, key="chart_curves")
    st.markdown("""
    <div style="text-align: center; color: #8b5cf6; font-family: Rajdhani; font-size: 0.9rem; letter-spacing: 2px; margin-top: 0.5rem;">
        ◆ INVESTMENT-RISK CURVES ◆ 对比工程投入与培训投入的风险变化趋势
    </div>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    
    # 赛博朋克页脚
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown(
        f"""
        <div style="text-align: center; padding: 2rem 0;">
            <div style="font-family: Orbitron; font-size: 1.2rem; background: linear-gradient(90deg, #00f5ff, #ff00ff); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 0.5rem;">
                CYBERPUNK RISK CONTROL SYSTEM v8.0
            </div>
            <div style="color: {COLORS['text_muted']}; font-family: Rajdhani; font-size: 0.9rem; letter-spacing: 3px;">
                DB4403/T 5-2024 | DB6101/T 3132-2022 | R=L×S MODEL
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =============================================================================
# 主入口
# =============================================================================
def main():
    render_sidebar()
    render_main_content()


if __name__ == "__main__":
    main()
