# dashboard_bancaire_reunion.py
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Configuration de la page
st.set_page_config(
    page_title="Dashboard Bancaire - Île de La Réunion",
    page_icon="🏝️",
    layout="wide",
    initial_sidebar_state="expanded"
)

class DashboardBancaireReunion:
    def __init__(self):
        self.banks = {
            'Banque de La Réunion (BLR)': {
                'type': 'Banque locale historique',
                'founded': 1849,
                'color': '#FF6B6B'
            },
            'Crédit Agricole de La Réunion': {
                'type': 'Coopérative bancaire', 
                'founded': 1904,
                'color': '#4ECDC4'
            },
            'Banque Française Commerciale Océan Indien (BFC OI)': {
                'type': 'Banque régionale',
                'founded': 1920,
                'color': '#45B7D1'
            },
            'Société Générale Réunion': {
                'type': 'Réseau national',
                'founded': 1964,
                'color': '#96CEB4'
            },
            'BNP Paribas Réunion': {
                'type': 'Réseau national',
                'founded': 1968,
                'color': '#FFEAA7'
            },
            'Banque Populaire Réunion': {
                'type': 'Réseau mutualiste',
                'founded': 1978,
                'color': '#DDA0DD'
            },
            'Caisse d\'Épargne Réunion': {
                'type': 'Réseau mutualiste',
                'founded': 1818,
                'color': '#98D8C8'
            },
            'Crédit Immobilier de l\'Océan Indien (CIOI)': {
                'type': 'Spécialiste immobilier',
                'founded': 1985,
                'color': '#F7DC6F'
            },
            'HSBC Réunion': {
                'type': 'Banque internationale',
                'founded': 2005,
                'color': '#BB8FCE'
            },
            'CIC Réunion': {
                'type': 'Réseau national',
                'founded': 1971,
                'color': '#85C1E9'
            }
        }
    
    def generate_sample_data(self):
        """Génère des données d'exemple réalistes pour La Réunion"""
        dates = pd.date_range(start='2020-01-01', end=datetime.now(), freq='D')
        
        data = {}
        
        for bank_name, info in self.banks.items():
            # Taux de base réalistes pour La Réunion
            base_deposit = np.random.uniform(0.5, 2.0)
            base_lending = np.random.uniform(2.5, 4.5)
            base_mortgage = base_lending - np.random.uniform(0.3, 0.8)
            
            # Simulation de variations temporelles réalistes
            deposit_rates = []
            lending_rates = []
            mortgage_rates = []
            assets = []
            
            base_asset = np.random.uniform(500, 5000)  # Millions d'euros
            
            for i, date in enumerate(dates):
                # CORRECTION : Initialiser inflation_effect à 0 par défaut
                inflation_effect = 0
                
                # Tendances saisonnières + bruit
                seasonal = 0.1 * np.sin(2 * np.pi * i / 365)
                noise_deposit = np.random.normal(0, 0.05)
                noise_lending = np.random.normal(0, 0.08)
                noise_mortgage = np.random.normal(0, 0.06)
                
                # Effet COVID (baisse des taux en 2020)
                covid_effect = 0
                if date.year == 2020 and date.month <= 6:
                    covid_effect = -0.5
                elif date.year >= 2022:
                    # Remontée progressive des taux
                    inflation_effect = 0.01 * (date.year - 2022) + 0.002 * date.month
                
                deposit_rate = max(0.1, base_deposit + seasonal + noise_deposit + covid_effect + inflation_effect)
                lending_rate = max(1.5, base_lending + seasonal + noise_lending + covid_effect + inflation_effect)
                mortgage_rate = max(1.0, base_mortgage + seasonal + noise_mortgage + covid_effect + inflation_effect)
                
                # Croissance progressive des actifs
                asset_growth = np.random.normal(0.0002, 0.001)
                if i == 0:
                    asset_value = base_asset
                else:
                    asset_value = assets[-1] * (1 + asset_growth)
                
                deposit_rates.append(deposit_rate)
                lending_rates.append(lending_rate)
                mortgage_rates.append(mortgage_rate)
                assets.append(asset_value)
            
            data[bank_name] = pd.DataFrame({
                'Date': dates,
                'Taux Dépôt': deposit_rates,
                'Taux Prêt': lending_rates,
                'Taux Hypothèque': mortgage_rates,
                'Actifs (M€)': assets
            })
        
        return data
    
    def calculate_current_metrics(self, data):
        """Calcule les métriques actuelles"""
        metrics = {}
        
        for bank_name, df in data.items():
            latest = df.iloc[-1]
            metrics[bank_name] = {
                'Taux Dépôt': latest['Taux Dépôt'],
                'Taux Prêt': latest['Taux Prêt'],
                'Taux Hypothèque': latest['Taux Hypothèque'],
                'Actifs (M€)': latest['Actifs (M€)'],
                'Spread': latest['Taux Prêt'] - latest['Taux Dépôt']
            }
        
        return metrics
    
    def create_interest_rates_chart(self, data, selected_banks):
        """Crée un graphique des taux d'intérêt"""
        fig = go.Figure()
        
        for bank in selected_banks:
            df = data[bank]
            color = self.banks[bank]['color']
            
            fig.add_trace(go.Scatter(
                x=df['Date'], 
                y=df['Taux Dépôt'],
                name=f"{bank} - Dépôt",
                line=dict(color=color, width=2),
                opacity=0.8
            ))
            
            fig.add_trace(go.Scatter(
                x=df['Date'], 
                y=df['Taux Prêt'],
                name=f"{bank} - Prêt",
                line=dict(color=color, width=2, dash='dash'),
                opacity=0.8
            ))
        
        fig.update_layout(
            title="Évolution des Taux d'Intérêt - Banques de La Réunion",
            xaxis_title="Date",
            yaxis_title="Taux (%)",
            hovermode='x unified',
            height=500
        )
        
        return fig
    
    def create_spread_comparison(self, metrics):
        """Crée un graphique de comparaison des spreads"""
        banks = list(metrics.keys())
        spreads = [metrics[bank]['Spread'] for bank in banks]
        deposit_rates = [metrics[bank]['Taux Dépôt'] for bank in banks]
        lending_rates = [metrics[bank]['Taux Prêt'] for bank in banks]
        colors = [self.banks[bank]['color'] for bank in banks]
        
        fig = go.Figure(data=[
            go.Bar(name='Taux Dépôt', x=banks, y=deposit_rates, marker_color=colors),
            go.Bar(name='Taux Prêt', x=banks, y=lending_rates, marker_color=colors, opacity=0.7)
        ])
        
        fig.update_layout(
            title="Comparaison des Taux - Situation Actuelle",
            xaxis_title="Banques",
            yaxis_title="Taux (%)",
            barmode='group',
            height=400
        )
        
        return fig
    
    def create_assets_map(self, metrics):
        """Crée une visualisation des actifs par banque"""
        banks = list(metrics.keys())
        assets = [metrics[bank]['Actifs (M€)'] for bank in banks]
        colors = [self.banks[bank]['color'] for bank in banks]
        
        fig = px.treemap(
            names=banks,
            parents=[''] * len(banks),
            values=assets,
            color=assets,
            color_continuous_scale='Viridis',
            title="Répartition des Actifs par Banque (M€)"
        )
        
        fig.update_layout(height=500)
        return fig
    
    def create_mortgage_comparison(self, data, selected_banks):
        """Crée un graphique comparatif des taux hypothécaires"""
        fig = go.Figure()
        
        for bank in selected_banks:
            df = data[bank]
            color = self.banks[bank]['color']
            
            fig.add_trace(go.Scatter(
                x=df['Date'], 
                y=df['Taux Hypothèque'],
                name=bank,
                line=dict(color=color, width=3),
                opacity=0.8
            ))
        
        fig.update_layout(
            title="Comparaison des Taux Hypothécaires",
            xaxis_title="Date",
            yaxis_title="Taux Hypothèque (%)",
            hovermode='x unified',
            height=400
        )
        
        return fig

def main():
    st.title("🏝️ Dashboard Bancaire - Île de La Réunion")
    st.markdown("### Surveillance en Temps Réel des Taux d'Intérêt")
    
    # Initialisation
    dashboard = DashboardBancaireReunion()
    
    # Sidebar
    st.sidebar.title("🔧 Paramètres")
    st.sidebar.markdown("### Configuration de l'analyse")
    
    # Sélection des banques
    available_banks = list(dashboard.banks.keys())
    selected_banks = st.sidebar.multiselect(
        "Sélectionnez les banques à analyser:",
        available_banks,
        default=available_banks[:5]
    )
    
    # Période d'analyse
    period = st.sidebar.selectbox(
        "Période d'analyse:",
        ["3 mois", "6 mois", "1 an", "2 ans", "3 ans", "Toute la période"],
        index=2
    )
    
    # Génération des données
    with st.spinner("Génération des données en cours..."):
        all_data = dashboard.generate_sample_data()
        current_metrics = dashboard.calculate_current_metrics(all_data)
    
    # Métriques principales
    st.markdown("## 📊 Métriques Clés - Situation Actuelle")
    
    if selected_banks:
        cols = st.columns(min(4, len(selected_banks)))
        
        for idx, bank in enumerate(selected_banks):
            with cols[idx % len(cols)]:
                metrics = current_metrics[bank]
                st.metric(
                    label=bank,
                    value=f"{metrics['Taux Dépôt']:.2f}%",
                    delta=f"Spread: {metrics['Spread']:.2f}%",
                    delta_color="off"
                )
                st.caption(f"Prêt: {metrics['Taux Prêt']:.2f}% | Hypothèque: {metrics['Taux Hypothèque']:.2f}%")
    
    # Graphiques principaux
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 📈 Évolution des Taux d'Intérêt")
        rates_chart = dashboard.create_interest_rates_chart(all_data, selected_banks)
        st.plotly_chart(rates_chart, use_container_width=True)
    
    with col2:
        st.markdown("### 🏦 Comparaison des Taux Actuels")
        spread_chart = dashboard.create_spread_comparison(
            {bank: current_metrics[bank] for bank in selected_banks}
        )
        st.plotly_chart(spread_chart, use_container_width=True)
    
    # Section analyse hypothécaire
    st.markdown("## 🏠 Analyse des Taux Hypothécaires")
    
    col3, col4 = st.columns([3, 2])
    
    with col3:
        mortgage_chart = dashboard.create_mortgage_comparison(all_data, selected_banks)
        st.plotly_chart(mortgage_chart, use_container_width=True)
    
    with col4:
        st.markdown("### Classement Taux Hypothécaires")
        
        mortgage_rates = []
        for bank in selected_banks:
            rate = current_metrics[bank]['Taux Hypothèque']
            mortgage_rates.append((bank, rate))
        
        mortgage_rates.sort(key=lambda x: x[1])
        
        for i, (bank, rate) in enumerate(mortgage_rates, 1):
            color = dashboard.banks[bank]['color']
            st.markdown(
                f"<div style='background-color: {color}20; padding: 10px; border-radius: 5px; margin: 5px 0;'>"
                f"<b>{i}. {bank}</b><br>"
                f"<span style='font-size: 1.2em;'>{rate:.2f}%</span>"
                f"</div>",
                unsafe_allow_html=True
            )
    
    # Carte des actifs
    st.markdown("## 💰 Répartition des Actifs Bancaires")
    assets_map = dashboard.create_assets_map(current_metrics)
    st.plotly_chart(assets_map, use_container_width=True)
    
    # Tableau détaillé
    st.markdown("## 📋 Tableau de Bord Détaillé")
    
    detailed_data = []
    for bank in selected_banks:
        metrics = current_metrics[bank]
        bank_info = dashboard.banks[bank]
        detailed_data.append({
            'Banque': bank,
            'Type': bank_info['type'],
            'Fondation': bank_info['founded'],
            'Taux Dépôt (%)': f"{metrics['Taux Dépôt']:.2f}",
            'Taux Prêt (%)': f"{metrics['Taux Prêt']:.2f}",
            'Taux Hypothèque (%)': f"{metrics['Taux Hypothèque']:.2f}",
            'Spread (%)': f"{metrics['Spread']:.2f}",
            'Actifs (M€)': f"{metrics['Actifs (M€)']:,.0f}"
        })
    
    df_detailed = pd.DataFrame(detailed_data)
    st.dataframe(df_detailed, use_container_width=True)
    
    # Recommandations
    st.markdown("## 💡 Recommandations")
    
    if selected_banks:
        best_deposit = min(selected_banks, key=lambda x: current_metrics[x]['Taux Dépôt'])
        best_lending = min(selected_banks, key=lambda x: current_metrics[x]['Taux Prêt'])
        best_mortgage = min(selected_banks, key=lambda x: current_metrics[x]['Taux Hypothèque'])
        
        col5, col6, col7 = st.columns(3)
        
        with col5:
            st.info(f"**🏆 Meilleur taux dépôt**\n\n{best_deposit}\n\n{current_metrics[best_deposit]['Taux Dépôt']:.2f}%")
        
        with col6:
            st.success(f"**🎯 Meilleur taux prêt**\n\n{best_lending}\n\n{current_metrics[best_lending]['Taux Prêt']:.2f}%")
        
        with col7:
            st.warning(f"**🏠 Meilleur taux hypothèque**\n\n{best_mortgage}\n\n{current_metrics[best_mortgage]['Taux Hypothèque']:.2f}%")
    
    # Footer
    st.markdown("---")
    st.markdown(
        "**📊 Dashboard développé spécifiquement pour l'analyse des banques de l'île de La Réunion** • "
        "Données simulées pour illustration • Mise à jour en temps réel"
    )

if __name__ == "__main__":
    main()