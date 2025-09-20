
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Seiten-Konfiguration
st.set_page_config(
    page_title="Raumzeiger-Diagramm",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Titel und Beschreibung
st.title("🔋 Raumzeiger-Diagramm (Stellbereich des Umrichters)")
st.markdown("""
Diese interaktive Anwendung visualisiert das **Raumzeiger-Diagramm** für dreiphasige Frequenzumrichter 
im α-β-Koordinatensystem (Clarke-Transformation).
""")

# Sidebar für Parameter
st.sidebar.header("📊 Raumzeiger Parameter")

# Referenzvektor Parameter
st.sidebar.subheader("Referenzvektor u")
ref_angle = st.sidebar.slider(
    "Winkel (°)", 
    min_value=0, max_value=360, value=30, step=5,
    help="Winkel des Referenzvektors u im α-β-System"
)
ref_magnitude = st.sidebar.slider(
    "Magnitude", 
    min_value=0.0, max_value=0.8, value=0.5, step=0.05,
    help="Magnitude des Referenzvektors (max = 2/3 für Grundvektoren)"
)

# Darstellungsoptionen
st.sidebar.subheader("🎨 Darstellungsoptionen")
show_grid = st.sidebar.checkbox("Koordinatengitter", value=True)
show_labels = st.sidebar.checkbox("Vektor-Labels", value=True)
show_coordinates = st.sidebar.checkbox("Koordinaten anzeigen", value=False)
vector_style = st.sidebar.selectbox(
    "Vektorstil",
    ["Pfeile", "Linien", "Pfeile + Linien"]
)

# PWM-Verfahren Auswahl
st.sidebar.subheader("⚙️ PWM-Verfahren")
pwm_method = st.sidebar.selectbox(
    "Modulationsverfahren",
    ["SVPWM", "DPWM", "AKZ-PWM", "NS-PWM", "5-Segment PWM"],
    help="Auswahl des PWM-Modulationsverfahrens für EMI-Analyse"
)

# Animation
animate = st.sidebar.checkbox("🔄 Animation", value=False)
if animate:
    animation_speed = st.sidebar.slider("Animationsgeschwindigkeit", 1, 10, 5)

# Hauptbereich mit Tabs
tab1, tab2, tab3, tab4 = st.tabs(["📈 Raumzeiger-Diagramm", "📊 Koordinaten", "🔬 Analyse", "ℹ️ Info"])

with tab1:
    # Erstelle das Raumzeiger-Diagramm
    col1, col2 = st.columns([3, 1])

    with col1:
        fig, ax = plt.subplots(figsize=(10, 8))

        # Koordinatensystem Setup
        ax.set_xlim(-1.2, 1.2)
        ax.set_ylim(-1.2, 1.2)
        ax.set_aspect('equal')

        # Grid
        if show_grid:
            ax.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)

        # Hauptachsen
        ax.axhline(y=0, color='black', linewidth=1.5)
        ax.axvline(x=0, color='black', linewidth=1.5)

        # Achsenbeschriftung
        ax.set_xlabel('α', fontsize=14, fontweight='bold')
        ax.set_ylabel('β', fontsize=14, fontweight='bold', rotation=0, labelpad=15)

        # Tick-Positionen und Labels
        sqrt3 = np.sqrt(3)
        alpha_ticks = [-2/3, -1/3, 0, 1/3, 2/3]
        beta_ticks = [-1/sqrt3, -0.5/sqrt3, 0, 0.5/sqrt3, 1/sqrt3]

        ax.set_xticks(alpha_ticks)
        ax.set_yticks(beta_ticks)
        ax.set_xticklabels(['-²⁄₃', '-¹⁄₃', '0', '¹⁄₃', '²⁄₃'])
        ax.set_yticklabels(['-¹⁄√₃', '-¹⁄₂√₃', '0', '¹⁄₂√₃', '¹⁄√₃'])

        # Grundraumzeiger (RZ1-RZ6)
        angles = np.deg2rad([0, 60, 120, 180, 240, 300])
        magnitude = 2/3
        labels = ['RZ₁', 'RZ₂', 'RZ₃', 'RZ₄', 'RZ₅', 'RZ₆']
        colors = ['red', 'orange', 'green', 'blue', 'purple', 'brown']

        for i, (angle, label, color) in enumerate(zip(angles, labels, colors)):
            x = magnitude * np.cos(angle)
            y = magnitude * np.sin(angle)

            if vector_style in ["Pfeile", "Pfeile + Linien"]:
                ax.arrow(0, 0, x, y, head_width=0.04, head_length=0.06,
                        fc=color, ec=color, linewidth=2, length_includes_head=True)

            if vector_style in ["Linien", "Pfeile + Linien"]:
                ax.plot([0, x], [0, y], color=color, linewidth=2, alpha=0.7)

            if show_labels:
                ax.text(1.15*x, 1.15*y, label, fontsize=11, ha='center', va='center',
                       fontweight='bold', color=color)

        # Nullvektor
        ax.plot(0, 0, 'ko', markersize=8, zorder=5)
        if show_labels:
            ax.text(0.08, -0.08, 'RZ₀₊₇', fontsize=11, ha='left', va='top',
                   fontweight='bold', color='black')

        # Referenzvektor u
        u_angle_rad = np.deg2rad(ref_angle)
        u_x = ref_magnitude * np.cos(u_angle_rad)
        u_y = ref_magnitude * np.sin(u_angle_rad)

        ax.arrow(0, 0, u_x, u_y, head_width=0.035, head_length=0.05,
                fc='darkblue', ec='darkblue', linewidth=3, length_includes_head=True,
                zorder=4)

        if show_labels:
            ax.text(u_x + 0.08, u_y + 0.05, 'u', fontsize=14, color='darkblue',
                   fontweight='bold', zorder=4)

        # Titel
        ax.set_title(f'Stellbereich des Umrichters - {pwm_method}', 
                    fontsize=14, fontweight='bold', pad=20)

        st.pyplot(fig)
        plt.close()

    with col2:
        # Aktuelle Werte anzeigen
        st.markdown("### 📋 Aktuelle Werte")
        st.metric("Referenzwinkel", f"{ref_angle}°")
        st.metric("Magnitude", f"{ref_magnitude:.3f}")
        st.metric("α-Koordinate", f"{u_x:.3f}")
        st.metric("β-Koordinate", f"{u_y:.3f}")

        # PWM Information
        st.markdown("### ⚙️ PWM-Info")
        pwm_info = {
            "SVPWM": "Space Vector PWM - Standard-Verfahren",
            "DPWM": "Discontinuous PWM - Reduzierte Schaltverluste",
            "AKZ-PWM": "Aktive Kurzzeit PWM - EMI-optimiert",
            "NS-PWM": "Near State PWM - Harmonische Reduktion",
            "5-Segment PWM": "5-Segment PWM - THD-optimiert"
        }
        st.info(pwm_info[pwm_method])

with tab2:
    st.header("📊 Vektor-Koordinaten")

    # Erstelle Tabelle mit allen Vektorkoordinaten
    vector_data = []
    for i, angle in enumerate([0, 60, 120, 180, 240, 300]):
        angle_rad = np.deg2rad(angle)
        x = (2/3) * np.cos(angle_rad)
        y = (2/3) * np.sin(angle_rad)
        vector_data.append({
            "Vektor": f"RZ{i+1}",
            "Winkel [°]": angle,
            "α-Koordinate": f"{x:.3f}",
            "β-Koordinate": f"{y:.3f}",
            "Magnitude": f"{np.sqrt(x**2 + y**2):.3f}"
        })

    # Referenzvektor hinzufügen
    vector_data.append({
        "Vektor": "u (Referenz)",
        "Winkel [°]": ref_angle,
        "α-Koordinate": f"{u_x:.3f}",
        "β-Koordinate": f"{u_y:.3f}",
        "Magnitude": f"{ref_magnitude:.3f}"
    })

    df = pd.DataFrame(vector_data)
    st.dataframe(df, use_container_width=True)

    # Download als CSV
    csv = df.to_csv(index=False)
    st.download_button(
        label="📥 Koordinaten als CSV herunterladen",
        data=csv,
        file_name="raumzeiger_koordinaten.csv",
        mime="text/csv"
    )

    if show_coordinates:
        st.subheader("📐 Clarke-Transformation")
        st.latex(r"""
        \begin{bmatrix}
        α \\
        β
        \end{bmatrix} = 
        \frac{2}{3} \begin{bmatrix}
        1 & -\frac{1}{2} & -\frac{1}{2} \\
        0 & \frac{\sqrt{3}}{2} & -\frac{\sqrt{3}}{2}
        \end{bmatrix}
        \begin{bmatrix}
        i_a \\ i_b \\ i_c
        \end{bmatrix}
        """)

with tab3:
    st.header("🔬 EMI-Analyse")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📈 Harmonische Analyse")

        # Simulierte Spektralanalyse
        freqs = np.linspace(0, 10000, 500)

        # Verschiedene PWM-Spektren (vereinfacht)
        if pwm_method == "SVPWM":
            spectrum = 40 + 20*np.log10(freqs/1000 + 0.1) * np.exp(-freqs/3000)
        elif pwm_method == "DPWM":
            spectrum = 35 + 15*np.log10(freqs/1000 + 0.1) * np.exp(-freqs/2500)
        elif pwm_method == "AKZ-PWM":
            spectrum = 30 + 10*np.log10(freqs/1000 + 0.1) * np.exp(-freqs/2000)
        else:
            spectrum = 38 + 18*np.log10(freqs/1000 + 0.1) * np.exp(-freqs/2800)

        # Rauschen hinzufügen
        spectrum += 2*np.random.randn(len(freqs))

        fig_spec, ax_spec = plt.subplots(figsize=(8, 5))
        ax_spec.plot(freqs, spectrum, 'b-', linewidth=2, label=f'{pwm_method} Spektrum')
        ax_spec.axhline(y=60, color='red', linestyle='--', linewidth=2, label='CISPR Grenzwert')
        ax_spec.set_xlabel('Frequenz [Hz]')
        ax_spec.set_ylabel('EMI Level [dBμV]')
        ax_spec.set_title(f'EMI-Spektrum - {pwm_method}')
        ax_spec.legend()
        ax_spec.grid(True, alpha=0.3)
        ax_spec.set_ylim(0, 80)

        st.pyplot(fig_spec)
        plt.close()

    with col2:
        st.subheader("📊 Modulationsvergleich")

        # Vergleichstabelle verschiedener PWM-Verfahren
        comparison_data = {
            "PWM-Verfahren": ["SVPWM", "DPWM", "AKZ-PWM", "NS-PWM", "5-Segment"],
            "THD [%]": [5.2, 6.8, 4.1, 5.9, 3.8],
            "EMI-Level [dBμV]": [58, 52, 45, 55, 61],
            "Schaltverluste": ["Mittel", "Niedrig", "Mittel", "Hoch", "Hoch"],
            "Implementierung": ["Einfach", "Mittel", "Komplex", "Mittel", "Komplex"]
        }

        comparison_df = pd.DataFrame(comparison_data)
        st.dataframe(comparison_df, use_container_width=True)

        # Radar Chart für PWM-Vergleich
        categories = ['THD', 'EMI', 'Effizienz', 'Komplexität']

        # Normalisierte Werte für aktuelles PWM-Verfahren
        values_map = {
            "SVPWM": [7, 6, 8, 9],
            "DPWM": [5, 8, 9, 7], 
            "AKZ-PWM": [9, 9, 7, 4],
            "NS-PWM": [6, 7, 6, 7],
            "5-Segment PWM": [9, 5, 5, 4]
        }

        values = values_map[pwm_method]

        # Einfaches Balkendiagramm statt Radar Chart
        fig_bar, ax_bar = plt.subplots(figsize=(8, 5))
        bars = ax_bar.bar(categories, values, color=['blue', 'red', 'green', 'orange'])
        ax_bar.set_ylim(0, 10)
        ax_bar.set_ylabel('Bewertung (1-10)')
        ax_bar.set_title(f'Bewertung - {pwm_method}')

        # Werte auf Balken anzeigen
        for bar, value in zip(bars, values):
            height = bar.get_height()
            ax_bar.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                       f'{value}', ha='center', va='bottom')

        st.pyplot(fig_bar)
        plt.close()

with tab4:
    st.header("ℹ️ Informationen")

    st.markdown("""
    ### 🎯 Über diese Anwendung

    Diese Streamlit-Anwendung visualisiert das **Raumzeiger-Diagramm** für dreiphasige Frequenzumrichter.
    Das Diagramm zeigt den Stellbereich im α-β-Koordinatensystem basierend auf der Clarke-Transformation.

    ### 🔧 Funktionen

    - **Interaktive Parameter**: Anpassung von Referenzvektor-Winkel und -Magnitude
    - **PWM-Verfahren**: Vergleich verschiedener Modulationsstrategien
    - **EMI-Analyse**: Spektralanalyse und Harmonische Bewertung
    - **Koordinaten-Export**: Download der Vektordaten als CSV
    - **Responsive Design**: Optimiert für verschiedene Bildschirmgrößen

    ### 📚 Technischer Hintergrund

    **Raumzeigermodulation (Space Vector PWM)** ist ein Verfahren zur Ansteuerung dreiphasiger 
    Frequenzumrichter. Die sechs Grundvektoren (RZ₁-RZ₆) repräsentieren die möglichen 
    Schaltzustände des Umrichters.

    ### 🔬 EMI-Relevanz

    Verschiedene PWM-Verfahren haben unterschiedliche EMI-Eigenschaften:
    - **SVPWM**: Standard-Verfahren mit guter Balance
    - **AKZ-PWM**: Optimiert für niedrige EMI
    - **DPWM**: Reduzierte Schaltverluste

    ### 👨‍🎓 Für Ihre Forschung

    Diese Visualisierung unterstützt die Analyse verschiedener PWM-Strategien 
    für EMI-Reduktion in Frequenzumrichtern und kann für:
    - Vergleich von Modulationsverfahren
    - Harmonische Analyse
    - Lehre und Präsentationen

    verwendet werden.
    """)

    # Kontakt/Credits
    st.markdown("---")
    st.markdown("**Entwickelt für EMI-Forschung bei Frequenzumrichtern**")

# Footer
st.markdown("---")
st.markdown("⚡ **Raumzeiger-Diagramm Visualisierung** | Optimiert für EMI-Forschung")
