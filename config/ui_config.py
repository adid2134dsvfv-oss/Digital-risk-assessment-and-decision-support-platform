"""
赛博朋克风格UI配置模块

核心设计元素：
- 深色背景 (#0a0a0f, #0d1117)
- 霓虹色系 (青色 #00f5ff, 粉色 #ff00ff, 紫色 #8b5cf6)
- 发光效果 (box-shadow, text-shadow)
- 渐变边框
- 玻璃态效果 (backdrop-filter)
"""

from typing import Dict, List, Any


# =============================================================================
# 赛博朋克配色方案
# =============================================================================
COLORS = {
    # 背景色系 - 深邃黑暗
    'bg_primary': '#050508',       # 主背景 - 近纯黑
    'bg_secondary': '#0a0a0f',     # 次级背景
    'bg_card': '#0d1117',          # 卡片背景
    'bg_glass': 'rgba(13, 17, 23, 0.85)',  # 玻璃态背景
    'bg_hover': '#161b22',         # 悬停背景
    
    # 霓虹主色系
    'neon_cyan': '#00f5ff',        # 青色霓虹
    'neon_pink': '#ff00ff',        # 粉色霓虹
    'neon_purple': '#8b5cf6',      # 紫色霓虹
    'neon_blue': '#3b82f6',        # 蓝色霓虹
    'neon_green': '#00ff88',       # 绿色霓虹
    'neon_yellow': '#fbbf24',      # 黄色霓虹
    'neon_red': '#ff3860',         # 红色霓虹
    
    # 霓虹发光效果
    'glow_cyan': '0 0 10px #00f5ff, 0 0 20px #00f5ff, 0 0 30px rgba(0, 245, 255, 0.3)',
    'glow_pink': '0 0 10px #ff00ff, 0 0 20px #ff00ff, 0 0 30px rgba(255, 0, 255, 0.3)',
    'glow_purple': '0 0 10px #8b5cf6, 0 0 20px #8b5cf6, 0 0 30px rgba(139, 92, 246, 0.3)',
    
    # 渐变定义
    'gradient_primary': 'linear-gradient(135deg, #00f5ff 0%, #8b5cf6 50%, #ff00ff 100%)',
    'gradient_cyan_pink': 'linear-gradient(90deg, #00f5ff 0%, #ff00ff 100%)',
    'gradient_purple_blue': 'linear-gradient(135deg, #8b5cf6 0%, #3b82f6 100%)',
    'gradient_border': 'linear-gradient(135deg, #00f5ff, #8b5cf6, #ff00ff)',
    
    # 边框与分隔线
    'border_nebula': 'rgba(0, 245, 255, 0.3)',    # 星云蓝
    'border_pink': 'rgba(255, 0, 255, 0.3)',       # 霓虹粉
    'border_subtle': 'rgba(139, 92, 246, 0.2)',    # 淡紫
    
    # 风险等级霓虹色
    'risk_low': '#00f5ff',         # 低风险 - 青色
    'risk_medium': '#fbbf24',      # 中风险 - 金色
    'risk_high': '#ff9f43',        # 高风险 - 橙色
    'risk_critical': '#ff3860',    # 极高风险 - 霓虹红
    
    # 文字颜色
    'text_primary': '#ffffff',     # 主文字
    'text_secondary': '#a0aec0',   # 次文字
    'text_muted': '#64748b',       # 辅助文字
    'text_neon_cyan': '#00f5ff',   # 霓虹青文字
    'text_neon_pink': '#ff00ff',   # 霓虹粉文字
    
    # 特殊标记
    'white': '#ffffff',
    'black': '#000000',
    'current_marker': '#ff00ff',   # 当前位置标记 - 粉色
}


# =============================================================================
# 风险等级配置
# =============================================================================
RISK_LEVELS = {
    1: {
        'name': '低风险',
        'color': COLORS['neon_cyan'],
        'glow': COLORS['glow_cyan'],
        'bg_color': 'rgba(0, 245, 255, 0.15)',
        'threshold': 70,
        'description': '风险可控，保持常规管理',
    },
    2: {
        'name': '中风险',
        'color': COLORS['neon_yellow'],
        'glow': '0 0 10px #fbbf24, 0 0 20px rgba(251, 191, 36, 0.3)',
        'bg_color': 'rgba(251, 191, 36, 0.15)',
        'threshold': 160,
        'description': '需要关注，制定管控措施',
    },
    3: {
        'name': '高风险',
        'color': COLORS['neon_red'],
        'glow': '0 0 10px #ff3860, 0 0 20px rgba(255, 56, 96, 0.3)',
        'bg_color': 'rgba(255, 56, 96, 0.2)',
        'threshold': 320,
        'description': '必须整改，优先资源配置',
    },
    4: {
        'name': '极高风险',
        'color': '#ff0040',
        'glow': '0 0 15px #ff0040, 0 0 30px rgba(255, 0, 64, 0.5)',
        'bg_color': 'rgba(255, 0, 64, 0.25)',
        'threshold': float('inf'),
        'description': '立即停止，紧急处置',
    },
}


# =============================================================================
# 字体配置 - 未来科技感
# =============================================================================
FONTS = {
    'family': 'Orbitron, Rajdhani, SF Pro Display, -apple-system, BlinkMacSystemFont, sans-serif',
    'family_mono': 'JetBrains Mono, Fira Code, Consolas, monospace',
    
    # 字号
    'size_hero': 42,        # 主标题 - 巨大
    'size_title': 28,       # 页面标题
    'size_subtitle': 20,    # 副标题
    'size_heading': 18,     # 区块标题
    'size_body': 15,        # 正文
    'size_small': 13,       # 小字
    'size_tiny': 11,        # 标签
    
    # 图表专用
    'size_chart_title': 18,
    'size_axis': 13,
    'size_tick': 11,
    'size_annotation': 12,
}


# =============================================================================
# 布局尺寸配置
# =============================================================================
LAYOUT = {
    # 侧边栏
    'sidebar_min_width': 340,
    'sidebar_max_width': 380,
    
    # 卡片间距
    'card_padding': '1.75rem',
    'card_margin': '1.25rem',
    'card_border_radius': '16px',
    
    # 网格
    'grid_gap': '1.5rem',
    
    # 图表尺寸
    'chart_3d_height': 500,
    'chart_heatmap_height': 500,
    'chart_curve_height': 450,
    'chart_margin': {'l': 70, 'r': 50, 't': 80, 'b': 70},
    
    # 组件
    'button_height': '48px',
    'input_height': '48px',
}


# =============================================================================
# 图表样式配置 - 赛博朋克风格
# =============================================================================
CHART_STYLES = {
    # 3D曲面图颜色映射 - 赛博朋克渐变
    'risk_colorscale': [
        [0.0, '#00f5ff'],      # 低风险 - 青色霓虹
        [0.3, '#8b5cf6'],      # 中风险 - 紫色
        [0.6, '#ff00ff'],      # 高风险 - 粉色霓虹
        [1.0, '#ff3860'],      # 极高风险 - 红色霓虹
    ],
    
    # 风险等级离散颜色
    'risk_level_colors': {
        1: COLORS['neon_cyan'],
        2: COLORS['neon_yellow'],
        3: COLORS['neon_red'],
        4: '#ff0040',
    },
    
    # 相机视角配置（用于3D图表）
    'camera': {
        'eye': {'x': 1.6, 'y': -1.6, 'z': 1.3},
        'center': {'x': 0, 'y': 0, 'z': 0},
        'up': {'x': 0, 'y': 0, 'z': 1},
    },
    
    # 动画配置
    'animation_duration': 800,
}


# =============================================================================
# Streamlit页面配置
# =============================================================================
PAGE_CONFIG = {
    'page_title': '工业安全风险管控沙盒模拟器',
    'page_icon': '🔮',
    'layout': 'wide',
    'initial_sidebar_state': 'expanded',
}


# =============================================================================
# 赛博朋克CSS样式模板
# =============================================================================
def get_css_template() -> str:
    """获取赛博朋克CSS样式模板"""
    return f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800;900&family=Rajdhani:wght@300;400;500;600;700&display=swap');
        
        /* 全局背景 */
        .stApp {{
            background: radial-gradient(ellipse at top, #0d1117 0%, #050508 50%, #000000 100%) !important;
            font-family: '{FONTS['family']}' !important;
        }}
        
        /* 侧边栏 - 玻璃态效果 */
        [data-testid="stSidebar"] {{
            background: linear-gradient(180deg, 
                rgba(13, 17, 23, 0.98) 0%, 
                rgba(10, 10, 15, 0.95) 100%) !important;
            border-right: 1px solid rgba(0, 245, 255, 0.2) !important;
            box-shadow: 5px 0 30px rgba(0, 245, 255, 0.1) !important;
            min-width: {LAYOUT['sidebar_min_width']}px !important;
            max-width: {LAYOUT['sidebar_max_width']}px !important;
        }}
        
        /* 主标题 - 霓虹发光效果 */
        .main-title {{
            font-family: 'Orbitron', sans-serif !important;
            font-size: 3rem !important;
            font-weight: 800 !important;
            text-align: center !important;
            margin-bottom: 0.5rem !important;
            background: {COLORS['gradient_primary']} !important;
            -webkit-background-clip: text !important;
            -webkit-text-fill-color: transparent !important;
            background-clip: text !important;
            text-shadow: 0 0 30px rgba(0, 245, 255, 0.5) !important;
            letter-spacing: 2px !important;
            animation: titlePulse 3s ease-in-out infinite !important;
        }}
        
        @keyframes titlePulse {{
            0%, 100% {{ filter: brightness(1); }}
            50% {{ filter: brightness(1.2); }}
        }}
        
        /* 副标题 */
        .sub-title {{
            font-family: 'Rajdhani', sans-serif !important;
            font-size: 1.3rem !important;
            color: {COLORS['text_secondary']} !important;
            text-align: center !important;
            margin-bottom: 2rem !important;
            letter-spacing: 3px !important;
            text-transform: uppercase !important;
        }}
        
        /* 指标卡片 - 霓虹边框 */
        .metric-card {{
            background: linear-gradient(145deg, rgba(13, 17, 23, 0.9) 0%, rgba(10, 10, 15, 0.95) 100%) !important;
            border: 1px solid transparent !important;           background-clip: padding-box !important;
            position: relative !important;
            border-radius: {LAYOUT['card_border_radius']} !important;
            padding: {LAYOUT['card_padding']} !important;
            box-shadow: 0 0 20px rgba(0, 245, 255, 0.1),
                        inset 0 0 20px rgba(0, 245, 255, 0.02) !important;
            transition: all 0.4s ease !important;
        }}
        
        .metric-card::before {{
            content: '' !important;
            position: absolute !important;
            top: 0; left: 0; right: 0; bottom: 0 !important;
            border-radius: {LAYOUT['card_border_radius']} !important;
            padding: 1px !important;
            background: {COLORS['gradient_border']} !important;
            -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0) !important;
            -webkit-mask-composite: xor !important;
            mask-composite: exclude !important;
            opacity: 0.6 !important;
            transition: opacity 0.3s ease !important;
        }}
        
        .metric-card:hover::before {{
            opacity: 1 !important;
        }}
        
        .metric-card:hover {{
            box-shadow: 0 0 30px rgba(0, 245, 255, 0.2),
                        inset 0 0 30px rgba(0, 245, 255, 0.05) !important;
            transform: translateY(-2px) !important;
        }}
        
        /* 指标标签 */
        .metric-label {{
            font-family: 'Rajdhani', sans-serif !important;
            font-size: 0.9rem !important;
            color: {COLORS['text_muted']} !important;
            text-transform: uppercase !important;
            letter-spacing: 2px !important;
            margin-bottom: 0.75rem !important;
        }}
        
        /* 指标数值 */
        .metric-value {{
            font-family: 'Orbitron', sans-serif !important;
            font-size: 2.5rem !important;
            font-weight: 700 !important;
            color: {COLORS['text_primary']} !important;
            text-shadow: 0 0 10px currentColor !important;
        }}
        
        /* 图表容器 - 玻璃态 */
        .chart-container {{
            background: linear-gradient(145deg, rgba(13, 17, 23, 0.8) 0%, rgba(10, 10, 15, 0.9) 100%) !important;
            border: 1px solid rgba(0, 245, 255, 0.15) !important;
            border-radius: {LAYOUT['card_border_radius']} !important;
            padding: 1.25rem !important;
            margin-bottom: 1.5rem !important;
            box-shadow: 0 0 30px rgba(0, 0, 0, 0.5),
                        inset 0 1px 0 rgba(255, 255, 255, 0.05) !important;
            backdrop-filter: blur(10px) !important;
            position: relative !important;
            overflow: hidden !important;
        }}
        
        .chart-container::after {{
            content: '' !important;
            position: absolute !important;
            top: -50%; left: -50% !important;
            width: 200%; height: 200% !important;
            background: radial-gradient(circle, rgba(0, 245, 255, 0.03) 0%, transparent 70%) !important;
            pointer-events: none !important;
        }}
        
        /* 滑块样式 - 霓虹轨道 */
        .stSlider > div > div > div > div {{
            background: {COLORS['gradient_cyan_pink']} !important;
            box-shadow: 0 0 10px rgba(0, 245, 255, 0.5) !important;
        }}
        
        /* 按钮 - 霓虹效果 */
        .stButton > button {{
            background: linear-gradient(135deg, rgba(0, 245, 255, 0.1) 0%, rgba(139, 92, 246, 0.1) 100%) !important;
            color: {COLORS['neon_cyan']} !important;
            border: 1px solid {COLORS['neon_cyan']} !important;
            border-radius: 12px !important;
            font-family: 'Orbitron', sans-serif !important;
            font-weight: 600 !important;
            text-transform: uppercase !important;
            letter-spacing: 1px !important;
            box-shadow: 0 0 15px rgba(0, 245, 255, 0.2),
                        inset 0 0 15px rgba(0, 245, 255, 0.05) !important;
            transition: all 0.3s ease !important;
            position: relative !important;
            overflow: hidden !important;
        }}
        
        .stButton > button::before {{
            content: '' !important;
            position: absolute !important;
            top: 0; left: -100% !important;
            width: 100%; height: 100% !important;
            background: linear-gradient(90deg, transparent, rgba(0, 245, 255, 0.2), transparent) !important;
            transition: left 0.5s ease !important;
        }}
        
        .stButton > button:hover::before {{
            left: 100% !important;
        }}
        
        .stButton > button:hover {{
            box-shadow: 0 0 25px rgba(0, 245, 255, 0.4),
                        inset 0 0 25px rgba(0, 245, 255, 0.1) !important;
            transform: translateY(-2px) !important;
            text-shadow: 0 0 10px {COLORS['neon_cyan']} !important;
        }}
        
        /* 选择框样式 */
        .stSelectbox > div > div {{
            background: rgba(13, 17, 23, 0.9) !important;
            border: 1px solid rgba(0, 245, 255, 0.3) !important;
            border-radius: 8px !important;
            color: {COLORS['text_primary']} !important;
        }}
        
        /* 输入框样式 */
        .stTextInput > div > div > input {{
            background: rgba(13, 17, 23, 0.9) !important;
            border: 1px solid rgba(0, 245, 255, 0.3) !important;
            border-radius: 8px !important;
            color: {COLORS['text_primary']} !important;
            font-family: 'Rajdhani', sans-serif !important;
        }}
        
        /* 分隔线 - 霓虹 */
        hr {{
            border: none !important;
            height: 1px !important;
            background: linear-gradient(90deg, transparent, {COLORS['neon_cyan']}, transparent) !important;
            margin: 1.5rem 0 !important;
            opacity: 0.5 !important;
        }}
        
        /* 滚动条 - 赛博朋克 */
        ::-webkit-scrollbar {{
            width: 8px !important;
            height: 8px !important;
        }}
        
        ::-webkit-scrollbar-track {{
            background: {COLORS['bg_primary']} !important;
        }}
        
        ::-webkit-scrollbar-thumb {{
            background: linear-gradient(180deg, {COLORS['neon_cyan']}, {COLORS['neon_purple']}) !important;
            border-radius: 4px !important;
        }}
        
        ::-webkit-scrollbar-thumb:hover {{
            background: linear-gradient(180deg, {COLORS['neon_pink']}, {COLORS['neon_cyan']}) !important;
        }}
        
        /* 洞察框 - 霓虹边框 */
        .insight-box {{
            background: linear-gradient(135deg, rgba(0, 245, 255, 0.08) 0%, rgba(139, 92, 246, 0.08) 100%) !important;
            border-left: 3px solid {COLORS['neon_cyan']} !important;
            border-radius: 12px !important;
            padding: 1rem !important;
            margin: 0.75rem 0 !important;
            box-shadow: 0 0 15px rgba(0, 245, 255, 0.1) !important;
            backdrop-filter: blur(5px) !important;
        }}
        
        /* 风险徽章 */
        .risk-badge {{
            display: inline-block !important;
            padding: 0.5rem 1rem !important;
            border-radius: 9999px !important;
            font-family: 'Orbitron', sans-serif !important;
            font-size: 0.875rem !important;
            font-weight: 600 !important;
            text-transform: uppercase !important;
            letter-spacing: 1px !important;
            box-shadow: 0 0 15px currentColor !important;
        }}
        
        /* 动画效果 */
        @keyframes neonPulse {{
            0%, 100% {{ opacity: 1; }}
            50% {{ opacity: 0.7; }}
        }}
        
        @keyframes borderFlow {{
            0% {{ background-position: 0% 50%; }}
            50% {{ background-position: 100% 50%; }}
            100% {{ background-position: 0% 50%; }}
        }}
        
        /* 隐藏Streamlit默认元素 */
        #MainMenu {{ visibility: hidden !important; }}
        footer {{ visibility: hidden !important; }}
        header {{ visibility: hidden !important; }}
        
        /* 侧边栏标题 */
        .sidebar-title {{
            font-family: 'Orbitron', sans-serif !important;
            font-size: 1.5rem !important;
            font-weight: 700 !important;
            background: {COLORS['gradient_primary']} !important;
            -webkit-background-clip: text !important;
            -webkit-text-fill-color: transparent !important;
            text-align: center !important;
            margin-bottom: 1rem !important;
            letter-spacing: 2px !important;
        }}
        
        /* 侧边栏副标题 */
        .sidebar-subtitle {{
            font-family: 'Rajdhani', sans-serif !important;
            font-size: 0.875rem !important;
            color: {COLORS['text_muted']} !important;
            text-align: center !important;
            letter-spacing: 3px !important;
            text-transform: uppercase !important;
        }}
    </style>
    """


# =============================================================================
# 导出统一配置字典
# =============================================================================
UI_CONFIG = {
    'colors': COLORS,
    'risk_levels': RISK_LEVELS,
    'fonts': FONTS,
    'layout': LAYOUT,
    'chart_styles': CHART_STYLES,
    'page_config': PAGE_CONFIG,
}
