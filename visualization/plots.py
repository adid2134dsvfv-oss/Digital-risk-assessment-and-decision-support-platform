"""
赛博朋克风格3D可视化模块

提供工业安全风险评估的专业级可视化组件：
1. 3D风险地形曲面图 - 可360度旋转，赛博朋克霓虹风格
2. 动态交互式热力图 - 霓虹色彩，悬停交互
3. 投入-风险曲线 - 发光效果，动态标记

所有图表采用统一的赛博朋克视觉风格。
"""

import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from typing import Dict, Tuple, Optional
import sys
import os

# 添加父目录到路径以导入engine
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import RiskSimulator


# =============================================================================
# 可视化配置字典 - 赛博朋克风格
# =============================================================================
VISUALIZATION_CONFIG = {
    # 赛博朋克颜色方案
    'colors': {
        'bg_dark': '#050508',
        'bg_card': '#0d1117',
        'neon_cyan': '#00f5ff',
        'neon_pink': '#ff00ff',
        'neon_purple': '#8b5cf6',
        'neon_blue': '#3b82f6',
        'neon_green': '#00ff88',
        'neon_yellow': '#fbbf24',
        'neon_red': '#ff3860',
        'text_primary': '#ffffff',
        'text_secondary': '#a0aec0',
        'text_muted': '#64748b',
        'white': '#ffffff',
        'current_marker': '#ff00ff',
    },
    
    # 3D曲面霓虹色彩映射 - 赛博朋克风格
    'risk_colorscale': [
        [0.0, '#00f5ff'],   # 青色霓虹 - 低风险
        [0.25, '#00c8ff'],  # 蓝色
        [0.5, '#8b5cf6'],   # 紫色 - 中风险
        [0.75, '#ff00ff'],  # 粉色霓虹 - 高风险
        [1.0, '#ff3860'],   # 红色霓虹 - 极高风险
    ],
    
    # 风险等级霓虹颜色
    'risk_level_colors': {
        1: '#00f5ff',   # 青色
        2: '#fbbf24',   # 金色
        3: '#ff3860',   # 红色
        4: '#ff0040',   # 深红
    },
    
    # 字体配置 - 未来科技感
    'fonts': {
        'family': 'Orbitron, Rajdhani, SF Pro Display, sans-serif',
        'size_title': 18,
        'size_axis': 13,
        'size_tick': 11,
        'size_annotation': 12,
    },
    
    # 图表尺寸
    'dimensions': {
        '3d_height': 520,
        'heatmap_height': 520,
        'curve_height': 450,
        'margin': dict(l=60, r=50, t=80, b=60),
    },
    
    # 相机视角配置 - 更好的初始视角
    'camera': {
        'eye': dict(x=1.8, y=-1.8, z=1.4),
        'center': dict(x=0, y=0, z=0),
        'up': dict(x=0, y=0, z=1),
    }
}


def get_risk_level_info(risk_score: float) -> Tuple[int, str, str]:
    """根据风险值获取风险等级信息"""
    if risk_score <= 70:
        return 1, '低风险', VISUALIZATION_CONFIG['risk_level_colors'][1]
    elif risk_score <= 160:
        return 2, '中风险', VISUALIZATION_CONFIG['risk_level_colors'][2]
    elif risk_score <= 320:
        return 3, '高风险', VISUALIZATION_CONFIG['risk_level_colors'][3]
    else:
        return 4, '极高风险', VISUALIZATION_CONFIG['risk_level_colors'][4]


def prepare_surface_data(simulator: RiskSimulator, grid_size: int = 30) -> pd.DataFrame:
    """准备3D曲面图数据 - 更高精度的网格"""
    # 保存当前状态
    current_eng = simulator.engineering_ratio
    current_train = simulator.training_ratio
    current_insp = simulator.inspection_ratio
    current_emerg = simulator.emergency_ratio
    
    # 生成更高密度的网格
    eng_values = np.linspace(0, 1, grid_size)
    train_values = np.linspace(0, 1, grid_size)
    
    data = []
    for eng in eng_values:
        for train in train_values:
            simulator.engineering_ratio = eng
            simulator.training_ratio = train
            simulator.inspection_ratio = train * 0.5
            simulator.emergency_ratio = 0.3
            
            metrics = simulator.calculate_risks()
            
            data.append({
                'engineering': eng,
                'training': train,
                'risk_score': metrics.risk_score,
                'risk_level': get_risk_level_info(metrics.risk_score)[0],
            })
    
    # 恢复原始状态
    simulator.engineering_ratio = current_eng
    simulator.training_ratio = current_train
    simulator.inspection_ratio = current_insp
    simulator.emergency_ratio = current_emerg
    simulator._cached_metrics = None
    
    return pd.DataFrame(data)


def plot_3d_risk_surface(
    simulator: RiskSimulator,
    current_eng: float,
    current_train: float,
    config: Optional[Dict] = None
) -> go.Figure:
    """
    绘制赛博朋克风格3D风险地形曲面图
    
    特性：
    - 可360度旋转查看
    - 霓虹色彩映射
    - 发光效果
    - 动态红点标记
    """
    cfg = config or VISUALIZATION_CONFIG
    colors = cfg['colors']
    
    # 准备数据 - 使用30x30高精度网格
    surface_df = prepare_surface_data(simulator, grid_size=30)
    pivot_df = surface_df.pivot(index='training', columns='engineering', values='risk_score')
    
    # 计算当前位置的风险值
    simulator.engineering_ratio = current_eng
    simulator.training_ratio = current_train
    current_metrics = simulator.calculate_risks()
    current_risk = current_metrics.risk_score
    
    # 创建3D曲面图
    fig = go.Figure()
    
    # 添加3D曲面 - 赛博朋克霓虹风格
    fig.add_trace(go.Surface(
        z=pivot_df.values,
        x=pivot_df.columns.values * 100,
        y=pivot_df.index.values * 100,
        colorscale=cfg['risk_colorscale'],
        colorbar=dict(
            title=dict(
                text='风险值',
                font=dict(color=colors['neon_cyan'], size=14, family='Orbitron'),
                side='right'
            ),
            tickfont=dict(color=colors['text_secondary'], size=11),
            thickness=20,
            len=0.75,
            x=1.05,
            bgcolor='rgba(5, 5, 8, 0.8)',
            bordercolor=colors['neon_cyan'],
            borderwidth=1,
        ),
        hovertemplate='<b style="color:#00f5ff">工程投入</b>: %{x:.0f}%<br>' +
                      '<b style="color:#ff00ff">培训投入</b>: %{y:.0f}%<br>' +
                      '<b style="color:#ff3860">风险值</b>: %{z:.1f}<extra></extra>',
        lighting=dict(
            ambient=0.75,
            diffuse=0.85,
            roughness=0.35,
            specular=0.75,
        ),
        contours=dict(
            z=dict(
                show=True, 
                usecolormap=True, 
                project_z=True, 
                size=25,
                color=colors['neon_cyan'],
                width=2,
            ),
            x=dict(show=True, color=colors['neon_purple'], width=1),
            y=dict(show=True, color=colors['neon_pink'], width=1),
        ),
        opacity=0.95,
    ))
    
    # 添加当前位置的动态红点 - 霓虹发光效果
    fig.add_trace(go.Scatter3d(
        x=[current_eng * 100],
        y=[current_train * 100],
        z=[current_risk],
        mode='markers+text',
        marker=dict(
            size=14,
            color=colors['current_marker'],
            symbol='diamond',
            line=dict(color=colors['white'], width=3),
            opacity=1.0,
        ),
        text=['⚡'],
        textposition='top center',
        textfont=dict(size=20, color=colors['neon_yellow']),
        name='当前位置',
        hovertemplate='<b style="color:#ff00ff">⚡ 当前位置</b><br>' +
                      '工程投入: %{x:.0f}%<br>' +
                      '培训投入: %{y:.0f}%<br>' +
                      '风险值: %{z:.1f}<extra></extra>',
    ))
    
    # 添加垂直投影线 - 霓虹效果
    fig.add_trace(go.Scatter3d(
        x=[current_eng * 100, current_eng * 100],
        y=[current_train * 100, current_train * 100],
        z=[0, current_risk * 0.95],
        mode='lines',
        line=dict(
            color=colors['current_marker'], 
            width=4, 
            dash='dot',
        ),
        hoverinfo='skip',
        showlegend=False,
    ))
    
    # 配置布局 - 赛博朋克风格
    fig.update_layout(
        title=dict(
            text='<b>3D RISK TERRAIN</b><br><sup>CYBERPUNK VISUALIZATION</sup>',
            font=dict(
                family='Orbitron',
                size=20,
                color=colors['neon_cyan']
            ),
            x=0.5,
            xanchor='center',
        ),
        paper_bgcolor=colors['bg_dark'],
        plot_bgcolor=colors['bg_dark'],
        font=dict(
            family='Orbitron',
            color=colors['text_primary']
        ),
        scene=dict(
            xaxis=dict(
                title=dict(
                    text='工程投入 (%)',
                    font=dict(color=colors['neon_cyan'], size=14, family='Orbitron')
                ),
                tickfont=dict(color=colors['text_secondary'], size=11),
                gridcolor='rgba(0, 245, 255, 0.15)',
                backgroundcolor='rgba(13, 17, 23, 0.5)',
                showbackground=True,
                range=[0, 100],
                showspikes=True,
                spikecolor=colors['neon_cyan'],
                spikethickness=2,
            ),
            yaxis=dict(
                title=dict(
                    text='培训投入 (%)',
                    font=dict(color=colors['neon_pink'], size=14, family='Orbitron')
                ),
                tickfont=dict(color=colors['text_secondary'], size=11),
                gridcolor='rgba(255, 0, 255, 0.15)',
                backgroundcolor='rgba(13, 17, 23, 0.5)',
                showbackground=True,
                range=[0, 100],
                showspikes=True,
                spikecolor=colors['neon_pink'],
                spikethickness=2,
            ),
            zaxis=dict(
                title=dict(
                    text='风险值 R=L×S',
                    font=dict(color=colors['neon_red'], size=14, family='Orbitron')
                ),
                tickfont=dict(color=colors['text_secondary'], size=11),
                gridcolor='rgba(255, 56, 96, 0.15)',
                backgroundcolor='rgba(13, 17, 23, 0.5)',
                showbackground=True,
                showspikes=True,
                spikecolor=colors['neon_red'],
                spikethickness=2,
            ),
            camera=cfg['camera'],
            aspectratio=dict(x=1.1, y=1.1, z=0.8),
            # 启用所有交互模式
            dragmode='orbit',
        ),
        margin=cfg['dimensions']['margin'],
        height=cfg['dimensions']['3d_height'],
        showlegend=False,
        # 启用所有交互工具
        modebar=dict(
            bgcolor='rgba(5, 5, 8, 0.8)',
            color=colors['neon_cyan'],
            activecolor=colors['neon_pink'],
        ),
    )
    
    return fig


def prepare_heatmap_data(simulator: RiskSimulator, discrete_points: int = 8) -> pd.DataFrame:
    """准备热力图数据"""
    current_eng = simulator.engineering_ratio
    current_train = simulator.training_ratio
    current_insp = simulator.inspection_ratio
    current_emerg = simulator.emergency_ratio
    
    eng_values = np.linspace(0, 1, discrete_points)
    train_values = np.linspace(0, 1, discrete_points)
    
    data = []
    for eng in eng_values:
        for train in train_values:
            simulator.engineering_ratio = eng
            simulator.training_ratio = train
            simulator.inspection_ratio = train * 0.5
            simulator.emergency_ratio = 0.3
            
            metrics = simulator.calculate_risks()
            level, name, color = get_risk_level_info(metrics.risk_score)
            
            data.append({
                'engineering': eng,
                'training': train,
                'risk_score': metrics.risk_score,
                'risk_level': level,
                'risk_name': name,
                'color': color,
            })
    
    simulator.engineering_ratio = current_eng
    simulator.training_ratio = current_train
    simulator.inspection_ratio = current_insp
    simulator.emergency_ratio = current_emerg
    simulator._cached_metrics = None
    
    return pd.DataFrame(data)


def plot_interactive_heatmap(
    simulator: RiskSimulator,
    current_eng: float,
    current_train: float,
    config: Optional[Dict] = None
) -> go.Figure:
    """赛博朋克风格动态交互式热力图"""
    cfg = config or VISUALIZATION_CONFIG
    colors = cfg['colors']
    
    heatmap_df = prepare_heatmap_data(simulator, discrete_points=8)
    
    pivot_risk = heatmap_df.pivot(index='training', columns='engineering', values='risk_score')
    pivot_level = heatmap_df.pivot(index='training', columns='engineering', values='risk_level')
    
    level_to_num = {1: 1, 2: 2, 3: 3, 4: 4}
    z_values = np.array([[level_to_num[l] for l in row] for row in pivot_level.values])
    
    hover_text = []
    for i, train in enumerate(pivot_risk.index):
        row_text = []
        for j, eng in enumerate(pivot_risk.columns):
            risk = pivot_risk.iloc[i, j]
            level_name = heatmap_df[
                (heatmap_df['engineering'] == eng) & 
                (heatmap_df['training'] == train)
            ]['risk_name'].values[0]
            
            text = (f'<b style="color:#00f5ff">工程投入</b>: {eng*100:.0f}%<br>' +
                    f'<b style="color:#ff00ff">培训投入</b>: {train*100:.0f}%<br>' +
                    f'<b style="color:#ff3860">风险值</b>: {risk:.1f}<br>' +
                    f'<b style="color:#fbbf24">风险等级</b>: {level_name}')
            row_text.append(text)
        hover_text.append(row_text)
    
    fig = go.Figure()
    
    # 霓虹热力图
    fig.add_trace(go.Heatmap(
        z=z_values,
        x=[f'{v*100:.0f}%' for v in pivot_risk.columns],
        y=[f'{v*100:.0f}%' for v in pivot_risk.index],
        colorscale=[
            [0, cfg['risk_level_colors'][1]],
            [0.33, cfg['risk_level_colors'][2]],
            [0.66, cfg['risk_level_colors'][3]],
            [1, cfg['risk_level_colors'][4]],
        ],
        showscale=False,
        hoverongaps=False,
        hovertemplate='%{text}<extra></extra>',
        text=hover_text,
        opacity=0.9,
    ))
    
    # 当前位置标记 - 霓虹边框
    eng_idx = np.abs(pivot_risk.columns - current_eng).argmin()
    train_idx = np.abs(pivot_risk.index - current_train).argmin()
    current_eng_label = f'{pivot_risk.columns[eng_idx]*100:.0f}%'
    current_train_label = f'{pivot_risk.index[train_idx]*100:.0f}%'
    
    fig.add_trace(go.Scatter(
        x=[current_eng_label],
        y=[current_train_label],
        mode='markers',
        marker=dict(
            size=50,
            color='rgba(0,0,0,0)',
            line=dict(color=colors['white'], width=3),
            symbol='square',
        ),
        hovertemplate='<b style="color:#ff00ff">⚡ 当前位置</b><extra></extra>',
        showlegend=False,
    ))
    
    # 中心点
    fig.add_trace(go.Scatter(
        x=[current_eng_label],
        y=[current_train_label],
        mode='markers',
        marker=dict(
            size=16,
            color=colors['current_marker'],
            symbol='diamond',
            line=dict(color=colors['white'], width=2),
        ),
        hoverinfo='skip',
        showlegend=False,
    ))
    
    # 图例
    legend_items = [
        ('低风险', cfg['risk_level_colors'][1]),
        ('中风险', cfg['risk_level_colors'][2]),
        ('高风险', cfg['risk_level_colors'][3]),
        ('极高风险', cfg['risk_level_colors'][4]),
    ]
    
    for i, (name, color) in enumerate(legend_items):
        fig.add_trace(go.Scatter(
            x=[None],
            y=[None],
            mode='markers',
            marker=dict(size=18, color=color, line=dict(color='white', width=1)),
            name=name,
            showlegend=True,
        ))
    
    fig.update_layout(
        title=dict(
            text='<b>RISK MATRIX</b><br><sup>CYBERPUNK HEATMAP</sup>',
            font=dict(family='Orbitron', size=20, color=colors['neon_pink']),
            x=0.5,
        ),
        paper_bgcolor=colors['bg_dark'],
        plot_bgcolor=colors['bg_card'],
        font=dict(family='Orbitron', color=colors['text_primary']),
        xaxis=dict(
            title=dict(text='工程控制投入', font=dict(color=colors['neon_cyan'], size=14)),
            tickfont=dict(color=colors['text_secondary'], size=11),
            gridcolor='rgba(0, 245, 255, 0.1)',
        ),
        yaxis=dict(
            title=dict(text='培训投入', font=dict(color=colors['neon_pink'], size=14)),
            tickfont=dict(color=colors['text_secondary'], size=11),
            gridcolor='rgba(255, 0, 255, 0.1)',
        ),
        legend=dict(
            orientation='h',
            yanchor='bottom',
            y=-0.2,
            xanchor='center',
            x=0.5,
            font=dict(color=colors['text_secondary'], size=12, family='Orbitron'),
            bgcolor='rgba(5, 5, 8, 0.8)',
            bordercolor=colors['neon_cyan'],
            borderwidth=1,
        ),
        margin=cfg['dimensions']['margin'],
        height=cfg['dimensions']['heatmap_height'],
    )
    
    return fig


def prepare_curve_data(simulator: RiskSimulator) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """准备投入-风险曲线数据"""
    current_eng = simulator.engineering_ratio
    current_train = simulator.training_ratio
    current_insp = simulator.inspection_ratio
    current_emerg = simulator.emergency_ratio
    
    # 工程投入变化曲线
    eng_values = np.linspace(0, 1, 60)
    eng_data = []
    for eng in eng_values:
        simulator.engineering_ratio = eng
        simulator.training_ratio = current_train
        simulator.inspection_ratio = current_insp
        simulator.emergency_ratio = current_emerg
        
        metrics = simulator.calculate_risks()
        eng_data.append({
            'ratio': eng,
            'ratio_percent': eng * 100,
            'risk_score': metrics.risk_score,
            'type': '工程投入变化',
        })
    
    # 培训投入变化曲线
    train_values = np.linspace(0, 1, 60)
    train_data = []
    for train in train_values:
        simulator.engineering_ratio = current_eng
        simulator.training_ratio = train
        simulator.inspection_ratio = train * 0.5
        simulator.emergency_ratio = current_emerg
        
        metrics = simulator.calculate_risks()
        train_data.append({
            'ratio': train,
            'ratio_percent': train * 100,
            'risk_score': metrics.risk_score,
            'type': '培训投入变化',
        })
    
    simulator.engineering_ratio = current_eng
    simulator.training_ratio = current_train
    simulator.inspection_ratio = current_insp
    simulator.emergency_ratio = current_emerg
    simulator._cached_metrics = None
    
    return pd.DataFrame(eng_data), pd.DataFrame(train_data)


def plot_investment_risk_curves(
    simulator: RiskSimulator,
    current_eng: float,
    current_train: float,
    config: Optional[Dict] = None
) -> go.Figure:
    """赛博朋克风格动态投入-风险曲线"""
    cfg = config or VISUALIZATION_CONFIG
    colors = cfg['colors']
    
    eng_df, train_df = prepare_curve_data(simulator)
    
    simulator.engineering_ratio = current_eng
    simulator.training_ratio = current_train
    current_metrics = simulator.calculate_risks()
    current_risk_eng = current_metrics.risk_score
    current_risk_train = current_metrics.risk_score
    
    fig = go.Figure()
    
    # 工程投入变化曲线 - 霓虹青色
    fig.add_trace(go.Scatter(
        x=eng_df['ratio_percent'],
        y=eng_df['risk_score'],
        mode='lines',
        name='工程投入变化',
        line=dict(color=colors['neon_cyan'], width=4),
        fill='tozeroy',
        fillcolor='rgba(0, 245, 255, 0.15)',
        hovertemplate='<b style="color:#00f5ff">工程投入</b>: %{x:.0f}%<br><b>风险值</b>: %{y:.1f}<extra></extra>',
    ))
    
    # 培训投入变化曲线 - 霓虹粉色
    fig.add_trace(go.Scatter(
        x=train_df['ratio_percent'],
        y=train_df['risk_score'],
        mode='lines',
        name='培训投入变化',
        line=dict(color=colors['neon_pink'], width=4),
        fill='tozeroy',
        fillcolor='rgba(255, 0, 255, 0.15)',
        hovertemplate='<b style="color:#ff00ff">培训投入</b>: %{x:.0f}%<br><b>风险值</b>: %{y:.1f}<extra></extra>',
    ))
    
    # 当前位置标记
    fig.add_trace(go.Scatter(
        x=[current_eng * 100],
        y=[current_risk_eng],
        mode='markers+text',
        name='当前工程投入',
        marker=dict(
            size=20,
            color=colors['neon_cyan'],
            symbol='circle',
            line=dict(color=colors['white'], width=3),
        ),
        text=['⚡'],
        textposition='top center',
        textfont=dict(size=16),
        hovertemplate='<b style="color:#00f5ff">⚡ 当前工程投入</b><br>投入: %{x:.0f}%<br>风险: %{y:.1f}<extra></extra>',
        showlegend=False,
    ))
    
    fig.add_trace(go.Scatter(
        x=[current_train * 100],
        y=[current_risk_train],
        mode='markers+text',
        name='当前培训投入',
        marker=dict(
            size=20,
            color=colors['neon_pink'],
            symbol='diamond',
            line=dict(color=colors['white'], width=3),
        ),
        text=['⚡'],
        textposition='top center',
        textfont=dict(size=16),
        hovertemplate='<b style="color:#ff00ff">⚡ 当前培训投入</b><br>投入: %{x:.0f}%<br>风险: %{y:.1f}<extra></extra>',
        showlegend=False,
    ))
    
    # 垂直虚线
    fig.add_vline(
        x=current_eng * 100,
        line=dict(color=colors['neon_cyan'], width=2, dash='dash'),
        annotation_text=f'工程: {current_eng*100:.0f}%',
        annotation_position='top',
        annotation=dict(font=dict(color=colors['neon_cyan'], size=11, family='Orbitron')),
    )
    
    fig.add_vline(
        x=current_train * 100,
        line=dict(color=colors['neon_pink'], width=2, dash='dash'),
        annotation_text=f'培训: {current_train*100:.0f}%',
        annotation_position='bottom',
        annotation=dict(font=dict(color=colors['neon_pink'], size=11, family='Orbitron')),
    )
    
    # 参考区域
    fig.add_vrect(
        x0=0, x1=30,
        fillcolor='rgba(0, 245, 255, 0.08)',
        layer='below',
        line_width=0,
    )
    fig.add_annotation(
        x=15, y=eng_df['risk_score'].max() * 0.95,
        text='<b style="color:#00f5ff">高效区</b>',
        showarrow=False,
        font=dict(color=colors['neon_cyan'], size=12, family='Orbitron'),
    )
    
    fig.add_vrect(
        x0=70, x1=100,
        fillcolor='rgba(255, 56, 96, 0.08)',
        layer='below',
        line_width=0,
    )
    fig.add_annotation(
        x=85, y=eng_df['risk_score'].max() * 0.95,
        text='<b style="color:#ff3860">低效区</b>',
        showarrow=False,
        font=dict(color=colors['neon_red'], size=12, family='Orbitron'),
    )
    
    fig.update_layout(
        title=dict(
            text='<b>INVESTMENT-RISK CURVES</b><br><sup>CYBERPUNK ANALYTICS</sup>',
            font=dict(family='Orbitron', size=20, color=colors['neon_purple']),
            x=0.5,
        ),
        paper_bgcolor=colors['bg_dark'],
        plot_bgcolor='rgba(13, 17, 23, 0.5)',
        font=dict(family='Orbitron', color=colors['text_primary']),
        xaxis=dict(
            title=dict(text='投入比例 (%)', font=dict(color=colors['text_secondary'], size=14)),
            tickfont=dict(color=colors['text_muted'], size=11),
            gridcolor='rgba(139, 92, 246, 0.15)',
            range=[0, 100],
            zeroline=False,
        ),
        yaxis=dict(
            title=dict(text='风险值 R=L×S', font=dict(color=colors['text_secondary'], size=14)),
            tickfont=dict(color=colors['text_muted'], size=11),
            gridcolor='rgba(139, 92, 246, 0.15)',
            zeroline=False,
        ),
        legend=dict(
            orientation='h',
            yanchor='bottom',
            y=-0.22,
            xanchor='center',
            x=0.5,
            font=dict(color=colors['text_secondary'], size=12, family='Orbitron'),
            bgcolor='rgba(5, 5, 8, 0.8)',
            bordercolor=colors['neon_cyan'],
            borderwidth=1,
        ),
        margin=cfg['dimensions']['margin'],
        height=cfg['dimensions']['curve_height'],
        hovermode='x unified',
    )
    
    return fig
