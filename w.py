import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import time

# Page configuration
st.set_page_config(
    page_title="Battery Thermal Management System",
    page_icon="🔋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for futuristic design with animations
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;600;700&display=swap');
    
    * {
        font-family: 'Rajdhani', sans-serif;
    }
    
    h1, h2, h3, .futuristic-font {
        font-family: 'Orbitron', sans-serif;
    }
    
    .main-header {
        font-size: 3rem;
        color: #22C55E;
        text-align: center;
        margin-bottom: 1rem;
        font-family: 'Orbitron', sans-serif;
        text-shadow: 0 0 10px #22C55E, 0 0 20px #22C55E, 0 0 30px #22C55E;
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from { text-shadow: 0 0 10px #22C55E, 0 0 20px #22C55E; }
        to { text-shadow: 0 0 20px #22C55E, 0 0 30px #22C55E, 0 0 40px #22C55E; }
    }
    
    .sub-header {
        font-size: 1.8rem;
        color: #ffffff;
        background: linear-gradient(90deg, #1E293B 0%, #0F172A 100%);
        padding: 1rem 2rem;
        border-radius: 50px;
        border-left: 5px solid #22C55E;
        margin: 1rem 0;
        font-family: 'Orbitron', sans-serif;
        box-shadow: 0 0 20px rgba(34, 197, 94, 0.3);
        animation: slideIn 0.5s ease-out;
    }
    
    @keyframes slideIn {
        from { transform: translateX(-100px); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    
    .card {
        background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%);
        padding: 1.5rem;
        border-radius: 20px;
        border: 1px solid #22C55E;
        margin: 1rem 0;
        transition: all 0.3s ease;
        animation: fadeIn 0.5s ease-out;
        box-shadow: 0 0 30px rgba(0,0,0,0.5);
    }
    
    .card:hover {
        transform: translateY(-10px) scale(1.02);
        box-shadow: 0 0 30px #22C55E;
        border-color: #22C55E;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: scale(0.9); }
        to { opacity: 1; transform: scale(1); }
    }
    
    .success-text {
        color: #22C55E;
        font-weight: bold;
        font-family: 'Orbitron', sans-serif;
    }
    
    .warning-text {
        color: #F97316;
        font-weight: bold;
    }
    
    .danger-text {
        color: #EF4444;
        font-weight: bold;
    }
    
    .pulse {
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0% { box-shadow: 0 0 0 0 rgba(34, 197, 94, 0.7); }
        70% { box-shadow: 0 0 0 10px rgba(34, 197, 94, 0); }
        100% { box-shadow: 0 0 0 0 rgba(34, 197, 94, 0); }
    }
    
    .floating {
        animation: floating 3s ease-in-out infinite;
    }
    
    @keyframes floating {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-20px); }
        100% { transform: translateY(0px); }
    }
    
    .glowing-text {
        color: #22C55E;
        text-shadow: 0 0 10px #22C55E;
    }
    
    .stats-card {
        background: rgba(34, 197, 94, 0.1);
        border: 2px solid #22C55E;
        border-radius: 15px;
        padding: 1rem;
        text-align: center;
        backdrop-filter: blur(10px);
    }
    
    .temperature-gauge {
        width: 200px;
        height: 200px;
        margin: 0 auto;
    }
    
    .matrix-bg {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        z-index: -1;
        opacity: 0.1;
    }
</style>

<div class="matrix-bg" id="matrix"></div>

<script>
    const canvas = document.createElement('canvas');
    canvas.style.position = 'fixed';
    canvas.style.top = '0';
    canvas.style.left = '0';
    canvas.style.width = '100%';
    canvas.style.height = '100%';
    canvas.style.pointerEvents = 'none';
    canvas.style.zIndex = '-1';
    canvas.style.opacity = '0.1';
    document.body.appendChild(canvas);
    
    const ctx = canvas.getContext('2d');
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    
    const chars = "01";
    const charArray = chars.split("");
    const fontSize = 14;
    const columns = canvas.width / fontSize;
    const drops = [];
    
    for(let x = 0; x < columns; x++) {
        drops[x] = 1;
    }
    
    function draw() {
        ctx.fillStyle = 'rgba(0, 0, 0, 0.04)';
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        ctx.fillStyle = '#22C55E';
        ctx.font = fontSize + 'px monospace';
        
        for(let i = 0; i < drops.length; i++) {
            const text = charArray[Math.floor(Math.random() * charArray.length)];
            ctx.fillText(text, i * fontSize, drops[i] * fontSize);
            if(drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
                drops[i] = 0;
            }
            drops[i]++;
        }
    }
    setInterval(draw, 50);
</script>
""", unsafe_allow_html=True)

# Sidebar Navigation
with st.sidebar:
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <h1 class='futuristic-font' style='color: #22C55E;'>⚡ NEURAL<br>INTERFACE</h1>
    </div>
    """, unsafe_allow_html=True)
    
    st.image("https://img.icons8.com/fluency/96/battery.png", width=150)
    st.markdown('<hr style="border: 1px solid #22C55E;">', unsafe_allow_html=True)
    
    page = st.radio(
        "NAVIGATION",
        ["🏠 HOME", "🔬 THEORY", "🧊 PCM+FIN", "📊 RESULTS", "🧮 CALCULATORS", "📁 RESOURCES"],
        label_visibility="collapsed"
    )
    
    st.markdown('<hr style="border: 1px solid #22C55E;">', unsafe_allow_html=True)
    st.markdown('<p class="futuristic-font" style="color: #22C55E;">🌡️ LIVE TEMP</p>', unsafe_allow_html=True)
    temp_placeholder = st.empty()
    
    st.markdown('<p class="futuristic-font" style="color: #22C55E;">⚡ SYSTEM STATUS</p>', unsafe_allow_html=True)
    st.markdown('<div class="stats-card"><span style="color: #22C55E;">● ONLINE</span></div>', unsafe_allow_html=True)
    
    st.markdown('<hr style="border: 1px solid #22C55E;">', unsafe_allow_html=True)
    st.markdown("""
    <div style='text-align: center;'>
        <p class='futuristic-font' style='color: #22C55E;'>OPERATOR</p>
        <h3 style='color: white;'>KURIAN</h3>
        <p style='color: #94A3B8;'>THERMAL ENGINEER</p>
        <p style='color: #22C55E;'>LEVEL 3 ACCESS</p>
    </div>
    """, unsafe_allow_html=True)

# Session state
if 'calculations' not in st.session_state:
    st.session_state.calculations = []
if 'temp_history' not in st.session_state:
    st.session_state.temp_history = []

# Live temperature
current_temp = np.random.randint(35, 45)
temp_placeholder.markdown(f"""
<div style='text-align: center; background: #1E293B; padding: 10px; border-radius: 10px; border: 1px solid #22C55E;'>
    <h1 style='color: #22C55E; font-family: Orbitron;'>{current_temp}°C</h1>
    <p style='color: #94A3B8;'>BATTERY CORE</p>
</div>
""", unsafe_allow_html=True)

# ==================== HOME PAGE ====================
if page == "🏠 HOME":
    st.markdown('<h1 class="main-header">⚡ THERMAL MANAGEMENT SYSTEM</h1>', unsafe_allow_html=True)
    st.markdown('<h3 style="text-align: center; color: #94A3B8; font-family: Orbitron;">LI-ION BATTERY | PCM + FIN ENHANCEMENT</h3>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style='text-align: center; animation: floating 3s ease-in-out infinite;'>
            <img src="https://img.icons8.com/fluency/240/battery--v2.png" width="300">
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class='card' style='text-align: center;'>
            <h1 style='color: #EF4444; font-size: 3rem;'>🔥</h1>
            <h3 class='futuristic-font'>THERMAL RUNAWAY</h3>
            <p>Critical battery failure risk</p>
            <div class='stats-card'>RISK: HIGH</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='card' style='text-align: center;'>
            <h1 style='color: #22C55E; font-size: 3rem;'>❄️</h1>
            <h3 class='futuristic-font'>PCM SOLUTION</h3>
            <p>Phase Change Material cooling</p>
            <div class='stats-card'>EFFICIENCY: 85%</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class='card' style='text-align: center;'>
            <h1 style='color: #22C55E; font-size: 3rem;'>🔧</h1>
            <h3 class='futuristic-font'>FIN ENHANCEMENT</h3>
            <p>Aluminum fin array</p>
            <div class='stats-card'>GAIN: +40%</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class='card' style='text-align: center;'>
            <h1 style='color: #22C55E; font-size: 3rem;'>📊</h1>
            <h3 class='futuristic-font'>PERFORMANCE</h3>
            <p>Temperature reduction</p>
            <div class='stats-card'>-35%</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('<h2 class="sub-header">📡 LIVE TELEMETRY</h2>', unsafe_allow_html=True)
    
    fig = go.Figure()
    fig.add_trace(go.Indicator(
        mode="gauge+number+delta",
        value=current_temp,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "BATTERY TEMPERATURE", 'font': {'color': 'white', 'size': 20}},
        delta={'reference': 40, 'increasing': {'color': "#EF4444"}},
        gauge={
            'axis': {'range': [None, 80], 'tickcolor': "white"},
            'bar': {'color': "#22C55E"},
            'bgcolor': "#1E293B",
            'borderwidth': 2,
            'bordercolor': "#22C55E",
            'steps': [
                {'range': [0, 40], 'color': '#22C55E'},
                {'range': [40, 60], 'color': '#F97316'},
                {'range': [60, 80], 'color': '#EF4444'}],
            'threshold': {
                'line': {'color': "white", 'width': 4},
                'thickness': 0.75,
                'value': 60}}))
    
    fig.update_layout(
        paper_bgcolor="#0F172A",
        font={'color': "white", 'family': "Orbitron"},
        height=300
    )
    st.plotly_chart(fig, use_container_width=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class='stats-card'>
            <h3 class='futuristic-font'>COOLING RATE</h3>
            <h1 style='color: #22C55E;'>2.5 °C/min</h1>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='stats-card'>
            <h3 class='futuristic-font'>MAX TEMP</h3>
            <h1 style='color: #22C55E;'>45°C</h1>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class='stats-card'>
            <h3 class='futuristic-font'>EFFICIENCY</h3>
            <h1 style='color: #22C55E;'>92%</h1>
        </div>
        """, unsafe_allow_html=True)

# ==================== THEORY PAGE ====================
elif page == "🔬 THEORY":
    st.markdown('<h1 class="main-header">🔬 ADVANCED THERMAL THEORY</h1>', unsafe_allow_html=True)
    tabs = st.tabs(["⚡ THERMAL RUNAWAY", "❄️ PCM COOLING", "🔧 FIN ENHANCEMENT", "📐 EQUATIONS"])
    
    with tabs[0]:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("<h2 style='color: #22C55E;'>⚠️ THERMAL RUNAWAY PROTOCOL</h2>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            **Critical Temperature Thresholds:**
            - 🟢 **SAFE ZONE:** Below 40°C
            - 🟡 **WARNING ZONE:** 40-60°C
            - 🟠 **CRITICAL ZONE:** 60-80°C
            - 🔴 **RUNAWAY:** Above 80°C
            
            **Chain Reaction Process:**
            1. SEI layer decomposition (80-120°C)
            2. Electrolyte decomposition (100-150°C)
            3. Cathode decomposition (150-200°C)
            4. Complete thermal runaway (>200°C)
            """)
        with col2:
            danger_zones = pd.DataFrame({
                'Zone': ['Safe', 'Warning', 'Critical', 'Runaway'],
                'Min Temp': [0, 40, 60, 80],
                'Max Temp': [40, 60, 80, 120],
                'Color': ['#22C55E', '#F97316', '#EF4444', '#7F1D1D']
            })
            fig = go.Figure()
            for i, row in danger_zones.iterrows():
                fig.add_trace(go.Bar(
                    name=row['Zone'],
                    x=[row['Zone']],
                    y=[row['Max Temp'] - row['Min Temp']],
                    base=[row['Min Temp']],
                    marker_color=row['Color'],
                    text=[f"{row['Min Temp']}-{row['Max Temp']}°C"],
                    textposition='inside'
                ))
            fig.update_layout(
                title="Temperature Danger Zones",
                yaxis_title="Temperature (°C)",
                showlegend=False,
                plot_bgcolor='#1E293B',
                paper_bgcolor='#0F172A',
                font=dict(color='white')
            )
            st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with tabs[1]:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("<h2 style='color: #22C55E;'>❄️ PHASE CHANGE MATERIAL TECHNOLOGY</h2>", unsafe_allow_html=True)
        st.markdown("""
        **PCM Working Principle:**
        Phase Change Materials leverage latent heat absorption during solid-liquid transition to maintain constant temperature.
        
        **Thermodynamic Cycle:**
        1. **Solid State:** Heat conduction through solid PCM
        2. **Phase Transition:** Latent heat absorption at constant T
        3. **Liquid State:** Natural convection heat transfer
        4. **Regeneration:** Solidification during off-peak
        """)
        pcm_data = pd.DataFrame({
            'PCM Type': ['Paraffin RT42', 'Paraffin RT44HC', 'Salt Hydrate', 'Eutectic'],
            'Melting Point °C': [42, 44, 45, 38],
            'Latent Heat kJ/kg': [174, 250, 200, 180],
            'Conductivity W/mK': [0.2, 0.2, 0.5, 0.3],
            'Cost': ['Low', 'Medium', 'Low', 'High']
        })
        st.dataframe(pcm_data, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with tabs[2]:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("<h2 style='color: #22C55E;'>🔧 FIN ENHANCEMENT TECHNOLOGY</h2>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            **Fin Parameters:**
            - **Material:** Aluminum 6061 (k=237 W/mK)
            - **Geometry:** Rectangular pin fins
            - **Length:** 20-50 mm
            - **Thickness:** 1-3 mm
            - **Aspect Ratio:** 10-25
            - **Surface Area Increase:** 200-400%
            
            **Heat Transfer Enhancement:**
            - Conduction through fin
            - Convection from surface
            - Reduced thermal resistance
            """)
        with col2:
            L = np.linspace(0.01, 0.1, 100)
            k = 237
            h = 10
            t = 0.002
            m = np.sqrt(2*h/(k*t))
            efficiency = np.tanh(m*L)/(m*L)
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=L*1000, y=efficiency, mode='lines', line=dict(color='#22C55E', width=3), fill='tozeroy'))
            fig.update_layout(
                title="Fin Efficiency vs Length",
                xaxis_title="Length (mm)",
                yaxis_title="Efficiency",
                plot_bgcolor='#1E293B',
                paper_bgcolor='#0F172A',
                font=dict(color='white')
            )
            st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with tabs[3]:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("<h2 style='color: #22C55E;'>📐 GOVERNING EQUATIONS</h2>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### Heat Transfer")
            st.latex(r'''Q = hA(T_s - T_\infty)''')
            st.latex(r'''Q_{gen} = I^2R + IT\frac{dE}{dT}''')
            st.markdown("### Fin Analysis")
            st.latex(r'''\eta_f = \frac{\tanh(mL)}{mL}''')
            st.latex(r'''m = \sqrt{\frac{2h}{kt}}''')
        with col2:
            st.markdown("### PCM Energy")
            st.latex(r'''Q_{PCM} = m[C_p\Delta T + L]''')
            st.latex(r'''Ste = \frac{C_p\Delta T}{L}''')
            st.markdown("### Battery Thermal")
            st.latex(r'''\rho C_p \frac{\partial T}{\partial t} = \nabla \cdot (k\nabla T) + \dot{q}''')
        st.markdown('</div>', unsafe_allow_html=True)

# ==================== PCM+FIN PAGE ====================
elif page == "🧊 PCM+FIN":
    st.markdown('<h1 class="main-header">🧊 PCM + FIN DESIGN LAB</h1>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<h3 style="color: #22C55E;">PCM CONFIGURATOR</h3>', unsafe_allow_html=True)
        pcm_type = st.selectbox("Select PCM", ["Paraffin RT42", "Paraffin RT44HC", "Salt Hydrate", "Custom"])
        
        if pcm_type == "Custom":
            mp = st.slider("Melting Point (°C)", 30, 80, 45)
            lh = st.slider("Latent Heat (kJ/kg)", 100, 300, 200)
            tc = st.slider("Conductivity (W/mK)", 0.1, 1.0, 0.2)
        else:
            props = {
                "Paraffin RT42": {"mp": 42, "lh": 174, "tc": 0.2},
                "Paraffin RT44HC": {"mp": 44, "lh": 250, "tc": 0.2},
                "Salt Hydrate": {"mp": 45, "lh": 200, "tc": 0.5},
            }
            mp = props[pcm_type]["mp"]
            lh = props[pcm_type]["lh"]
            tc = props[pcm_type]["tc"]
        
        mass = st.slider("PCM Mass (kg)", 0.1, 5.0, 1.0)
        st.markdown(f"""
        <div class='stats-card'>
            <p>Melting Point: {mp}°C</p>
            <p>Latent Heat: {lh} kJ/kg</p>
            <p>Conductivity: {tc} W/mK</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<h3 style="color: #22C55E;">FIN OPTIMIZER</h3>', unsafe_allow_html=True)
        length = st.slider("Fin Length (mm)", 10, 100, 50)
        thickness = st.slider("Fin Thickness (mm)", 0.5, 5.0, 2.0)
        spacing = st.slider("Fin Spacing (mm)", 2, 20, 8)
        num_fins = st.slider("Number of Fins", 1, 100, 20)
        
        k = 237
        h = 10
        L = length/1000
        t = thickness/1000
        m = np.sqrt(2*h/(k*t))
        efficiency = np.tanh(m*L)/(m*L)
        area_ratio = 1 + (2*length/spacing)
        
        st.markdown(f"""
        <div class='stats-card'>
            <p>Fin Efficiency: {efficiency:.1%}</p>
            <p>Area Ratio: {area_ratio:.1f}x</p>
            <p>Thermal Resistance: {(1/(h*area_ratio)):.3f} °C/W</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<h3 style="color: #22C55E;">🔮 PERFORMANCE SIMULATION</h3>', unsafe_allow_html=True)
    heat_load = st.slider("Heat Load (W)", 20, 200, 100)
    
    T_ambient = 25
    T_no_cooling = T_ambient + heat_load/3
    T_pcm_only = T_ambient + heat_load/5
    T_pcm_fin = T_ambient + heat_load/8
    
    fig = go.Figure(data=[
        go.Bar(name='No Cooling', x=['Temperature'], y=[T_no_cooling], marker_color='#EF4444', text=[f'{T_no_cooling:.1f}°C']),
        go.Bar(name='PCM Only', x=['Temperature'], y=[T_pcm_only], marker_color='#F97316', text=[f'{T_pcm_only:.1f}°C']),
        go.Bar(name='PCM+Fin', x=['Temperature'], y=[T_pcm_fin], marker_color='#22C55E', text=[f'{T_pcm_fin:.1f}°C'])
    ])
    fig.update_layout(
        title="Temperature Comparison",
        yaxis_title="Temperature (°C)",
        barmode='group',
        plot_bgcolor='#1E293B',
        paper_bgcolor='#0F172A',
        font=dict(color='white'),
        showlegend=True
    )
    st.plotly_chart(fig, use_container_width=True)
    
    col1, col2, col3 = st.columns(3)
    col1.metric("No Cooling", f"{T_no_cooling:.1f}°C")
    col2.metric("PCM Only", f"{T_pcm_only:.1f}°C", f"↓{T_no_cooling-T_pcm_only:.1f}°C")
    col3.metric("PCM+Fin", f"{T_pcm_fin:.1f}°C", f"↓{T_no_cooling-T_pcm_fin:.1f}°C")
    st.markdown('</div>', unsafe_allow_html=True)

# ==================== RESULTS PAGE ====================
elif page == "📊 RESULTS":
    st.markdown('<h1 class="main-header">📊 EXPERIMENTAL RESULTS</h1>', unsafe_allow_html=True)
    time = np.linspace(0, 60, 100)
    
    T_without = 25 + 40 * (1 - np.exp(-time/15)) + 2*np.random.randn(100)
    T_pcm = 25 + 27 * (1 - np.exp(-time/20)) + 1.5*np.random.randn(100)
    T_pcm_fin = 25 + 20 * (1 - np.exp(-time/25)) + 1*np.random.randn(100)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=time, y=T_without, mode='lines', name='Without Cooling', line=dict(color='#EF4444', width=3, dash='dot'), fill='tonexty'))
    fig.add_trace(go.Scatter(x=time, y=T_pcm, mode='lines', name='With PCM', line=dict(color='#F97316', width=3, dash='dash'), fill='tonexty'))
    fig.add_trace(go.Scatter(x=time, y=T_pcm_fin, mode='lines', name='With PCM + Fin', line=dict(color='#22C55E', width=4), fill='tonexty'))
    fig.update_layout(
        title="Temperature Profile During Discharge",
        xaxis_title="Time (minutes)",
        yaxis_title="Temperature (°C)",
        plot_bgcolor='#1E293B',
        paper_bgcolor='#0F172A',
        font=dict(color='white'),
        hovermode='x unified',
        yaxis_range=[20, 70]
    )
    st.plotly_chart(fig, use_container_width=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class='card' style='text-align: center;'>
            <h3>NO COOLING</h3>
            <h1 style='color: #EF4444;'>65°C</h1>
            <p>Peak Temperature</p>
            <p>Cooling Rate: 1.2°C/min</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='card' style='text-align: center;'>
            <h3>PCM ONLY</h3>
            <h1 style='color: #F97316;'>52°C</h1>
            <p>Peak Temperature</p>
            <p>Cooling Rate: 1.8°C/min</p>
            <p style='color: #22C55E;'>↓13°C improvement</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class='card' style='text-align: center;'>
            <h3>PCM + FIN</h3>
            <h1 style='color: #22C55E;'>45°C</h1>
            <p>Peak Temperature</p>
            <p>Cooling Rate: 2.5°C/min</p>
            <p style='color: #22C55E;'>↓20°C improvement</p>
        </div>
        """, unsafe_allow_html=True)
    
    categories = ['Temp Control', 'Cooling Rate', 'Uniformity', 'Safety', 'Cost']
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(r=[3, 2, 2, 2, 5], theta=categories, fill='toself', name='No Cooling', line_color='#EF4444'))
    fig.add_trace(go.Scatterpolar(r=[7, 6, 7, 7, 4], theta=categories, fill='toself', name='PCM Only', line_color='#F97316'))
    fig.add_trace(go.Scatterpolar(r=[9, 9, 9, 9, 3], theta=categories, fill='toself', name='PCM+Fin', line_color='#22C55E'))
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 10]), bgcolor='#1E293B'),
        showlegend=True,
        paper_bgcolor='#0F172A',
        font=dict(color='white'),
        title="Performance Comparison"
    )
    st.plotly_chart(fig, use_container_width=True)

# ==================== CALCULATORS PAGE ====================
elif page == "🧮 CALCULATORS":
    st.markdown('<h1 class="main-header">🧮 ENGINEERING CALCULATORS</h1>', unsafe_allow_html=True)
    
    calc_type = st.selectbox(
        "Select Calculator",
        ["Fin Efficiency", "Heat Transfer", "PCM Storage", "Thermal Resistance", "Battery Heating"]
    )
    
    if calc_type == "Fin Efficiency":
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<h3 style="color: #22C55E;">FIN EFFICIENCY CALCULATOR</h3>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            k_value = st.number_input("Thermal Conductivity (W/mK)", min_value=10, max_value=500, value=237)
            L_value = st.number_input("Fin Length (m)", min_value=0.001, max_value=0.5, value=0.05, step=0.001)
            
        with col2:
            h_value = st.number_input("Heat Transfer Coeff (W/m²K)", min_value=1, max_value=100, value=10)
            t_value = st.number_input("Fin Thickness (m)", min_value=0.0001, max_value=0.01, value=0.002, step=0.0001)
        
        m = np.sqrt((2 * h_value) / (k_value * t_value))
        efficiency = np.tanh(m * L_value) / (m * L_value)
        
        st.markdown(f"""
        <div class='stats-card'>
            <h2 style='color: #22C55E;'>Fin Efficiency: {efficiency:.2%}</h2>
        </div>
        """, unsafe_allow_html=True)
        
        with st.expander("Show Calculation Details"):
            st.write(f"Fin Parameter (m): {m:.2f}")
            st.write(f"tanh(mL): {np.tanh(m * L_value):.4f}")
            st.write(f"mL: {m * L_value:.4f}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif calc_type == "Heat Transfer":
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<h3 style="color: #22C55E;">HEAT TRANSFER CALCULATOR</h3>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            h_ht_value = st.number_input("Heat Transfer Coeff (W/m²K)", min_value=1, max_value=1000, value=10)
            A_value = st.number_input("Surface Area (m²)", min_value=0.001, max_value=10.0, value=0.1, step=0.001)
            
        with col2:
            T_s_value = st.number_input("Surface Temperature (°C)", min_value=0, max_value=200, value=60)
            T_inf_value = st.number_input("Ambient Temperature (°C)", min_value=0, max_value=50, value=25)
        
        Q = h_ht_value * A_value * (T_s_value - T_inf_value)
        
        st.markdown(f"""
        <div class='stats-card'>
            <h2 style='color: #22C55E;'>Heat Transfer Rate: {Q:.2f} W</h2>
        </div>
        """, unsafe_allow_html=True)
        
        heat_flux = Q / A_value if A_value > 0 else 0
        st.metric("Heat Flux", f"{heat_flux:.2f} W/m²")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif calc_type == "PCM Storage":
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<h3 style="color: #22C55E;">PCM ENERGY STORAGE CALCULATOR</h3>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            m_pcm_value = st.number_input("PCM Mass (kg)", min_value=0.1, max_value=10.0, value=1.0, step=0.1)
            cp_pcm_value = st.number_input("Specific Heat (J/kgK)", min_value=1000, max_value=5000, value=2000, step=100)
            
        with col2:
            deltaT_value = st.number_input("Temperature Difference (K)", min_value=1, max_value=50, value=20)
            latent_value = st.number_input("Latent Heat (kJ/kg)", min_value=100, max_value=300, value=200, step=5)
        
        sensible = m_pcm_value * cp_pcm_value * deltaT_value / 1000
        latent_total = m_pcm_value * latent_value
        total = sensible + latent_total
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Sensible Heat", f"{sensible:.1f} kJ")
        col2.metric("Latent Heat", f"{latent_total:.1f} kJ")
        col3.metric("Total Energy", f"{total:.1f} kJ")
        
        power_value = st.number_input("Heat Load (W)", min_value=10, max_value=1000, value=100)
        storage_time = (total * 1000) / power_value
        st.metric("Estimated Cooling Time", f"{storage_time:.1f} seconds")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif calc_type == "Thermal Resistance":
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<h3 style="color: #22C55E;">THERMAL RESISTANCE CALCULATOR</h3>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            L_tr_value = st.number_input("Thickness (m)", min_value=0.0001, max_value=0.1, value=0.01, step=0.001)
            k_tr_value = st.number_input("Thermal Conductivity (W/mK)", min_value=0.1, max_value=500, value=200)
            
        with col2:
            A_tr_value = st.number_input("Cross-sectional Area (m²)", min_value=0.0001, max_value=1.0, value=0.01, step=0.001)
        
        R_th = L_tr_value / (k_tr_value * A_tr_value)
        
        st.markdown(f"""
        <div class='stats-card'>
            <h2 style='color: #22C55E;'>Thermal Resistance: {R_th:.4f} °C/W</h2>
        </div>
        """, unsafe_allow_html=True)
        
        Q_tr_value = st.number_input("Heat Flow (W)", min_value=1, max_value=1000, value=100)
        deltaT_tr = Q_tr_value * R_th
        st.metric("Temperature Difference", f"{deltaT_tr:.2f} °C")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    else:  # Battery Heating
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<h3 style="color: #22C55E;">BATTERY HEATING CALCULATOR</h3>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            I_value = st.number_input("Current (A)", min_value=1, max_value=100, value=10)
            R_value = st.number_input("Internal Resistance (Ω)", min_value=0.001, max_value=1.0, value=0.05, step=0.001)
            
        with col2:
            T_batt_value = st.number_input("Battery Temperature (°C)", min_value=20, max_value=80, value=40)
            dE_dT_value = st.number_input("Entropy Coefficient (V/K)", min_value=0.0001, max_value=0.001, value=0.0005, step=0.0001)
        
        Q_joule = I_value**2 * R_value
        Q_rev = I_value * (T_batt_value + 273) * dE_dT_value
        total_heat = Q_joule + Q_rev
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Joule Heating", f"{Q_joule:.2f} W")
        col2.metric("Reversible Heat", f"{Q_rev:.2f} W")
        col3.metric("Total Heat", f"{total_heat:.2f} W")
        
        mass_batt_value = st.number_input("Battery Mass (kg)", min_value=0.1, max_value=10.0, value=1.0, step=0.1)
        cp_batt_value = st.number_input("Battery Specific Heat (J/kgK)", min_value=500, max_value=2000, value=1000, step=50)
        
        temp_rise_rate = total_heat / (mass_batt_value * cp_batt_value) * 60
        st.metric("Temperature Rise Rate", f"{temp_rise_rate:.2f} °C/min")
        
        st.markdown('</div>', unsafe_allow_html=True)