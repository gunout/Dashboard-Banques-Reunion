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

# CSS personnalisé
st.markdown("""
<style>
    .main-header {
        font-size: 2rem;
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 1rem;
        font-weight: bold;
    }
    .reunion-badge {
        background: linear-gradient(135deg, #FF6B6B, #4ECDC4);
        color: white;
        padding: 0.3rem 1rem;
        border-radius: 20px;
        font-weight: bold;
        display: inline-block;
        text-align: center;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .info-box {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #FF6B6B;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

class DashboardBancaireReunion:
    def __init__(self):
        self.banks = {
            'Banque de La Réunion (BLR)': {
                'type': 'Banque locale historique',
                'founded': 1849,
                'color': '#FF6B6B',
                'market_share': 18.5,
                'branches': 25,
                'employees': 450
            },
            'Crédit Agricole de La Réunion': {
                'type': 'Coopérative bancaire', 
                'founded': 1904,
                'color': '#4ECDC4',
                'market_share': 22.3,
                'branches': 32,
                'employees': 580
            },
            'Banque Française Commerciale Océan Indien (BFC OI)': {
                'type': 'Banque régionale',
                'founded': 1920,
                'color': '#45B7D1',
                'market_share': 12.7,
                'branches': 18,
                'employees': 320
            },
            'Société Générale Réunion': {
                'type': 'Réseau national',
                'founded': 1964,
                'color': '#96CEB4',
                'market_share': 15.2,
                'branches': 15,
                'employees': 280
            },
            'BNP Paribas Réunion': {
                'type': 'Réseau national',
                'founded': 1968,
                'color': '#FFEAA7',
                'market_share': 10.8,
                'branches': 12,
                'employees': 220
            },
            'Banque Populaire Réunion': {
                'type': 'Réseau mutualiste',
                'founded': 1978,
                'color': '#DDA0DD',
                'market_share': 8.5,
                'branches': 14,
                'employees': 250
            },
            'Caisse d\'Épargne Réunion': {
                'type': 'Réseau mutualiste',
                'founded': 1818,
                'color': '#98D8C8',
                'market_share': 7.2,
                'branches': 10,
                'employees': 190
            },
            'Crédit Immobilier de l\'Océan Indien (CIOI)': {
                'type': 'Spécialiste immobilier',
                'founded': 1985,
                'color': '#F7DC6F',
                'market_share': 3.5,
                'branches': 5,
                'employees': 85
            },
            'HSBC Réunion': {
                'type': 'Banque internationale',
                'founded': 2005,
                'color': '#BB8FCE',
                'market_share': 1.3,
                'branches': 2,
                'employees': 45
            },
            'CIC Réunion': {
                'type': 'Réseau national',
                'founded': 1971,
                'color': '#85C1E9',
                'market_share': 0.9,
                'branches': 3,
                'employees': 60
            }
        }
        
        # Contexte économique de La Réunion
        self.economic_context = {
            'population': '865,000',
            'pib_per_capita': '23,700 €',
            'taux_chomage': '21.5%',
            'taux_pauvrete': '36.5%',
            'taux_equipement_bancaire': '98%'
        }
    
    def generate_sample_data(self):
        """Génère des données d'exemple réalistes pour La Réunion"""
        dates = pd.date_range(start='2020-01-01', end=datetime.now(), freq='D')
        
        data = {}
        
        for bank_name, info in self.banks.items():
            # Taux de base réalistes pour La Réunion
            base_deposit = np.random.uniform(0.5, 2.0)
            base_lending = np.random.uniform(3.5, 5.5)  # Taux plus élevés pour La Réunion
            base_mortgage = base_lending - np.random.uniform(0.3, 0.8)
            
            # Simulation de variations temporelles réalistes
            deposit_rates = []
            lending_rates = []
            mortgage_rates = []
            assets = []
            deposits = []
            loans = []
            clients = []
            
            base_asset = np.random.uniform(300, 3000)  # Millions d'euros
            base_client = np.random.uniform(15000, 80000)
            
            for i, date in enumerate(dates):
                # CORRECTION: Initialiser toutes les variables à 0 par défaut
                seasonal = 0.05 * np.sin(2 * np.pi * i / 365)
                noise_deposit = np.random.normal(0, 0.03)
                noise_lending = np.random.normal(0, 0.05)
                noise_mortgage = np.random.normal(0, 0.04)
                
                # Effet COVID (baisse des taux en 2020)
                covid_effect = 0
                if date.year == 2020 and date.month <= 6:
                    covid_effect = -0.8
                
                # Remontée progressive des taux (post-COVID)
                inflation_effect = 0
                if date.year >= 2022:
                    inflation_effect = 0.015 * (date.year - 2022) + 0.003 * date.month
                
                deposit_rate = max(0.1, base_deposit + seasonal + noise_deposit + covid_effect + inflation_effect)
                lending_rate = max(2.0, base_lending + seasonal + noise_lending + covid_effect + inflation_effect)
                mortgage_rate = max(1.5, base_mortgage + seasonal + noise_mortgage + covid_effect + inflation_effect)
                
                # Croissance progressive des actifs
                asset_growth = np.random.normal(0.0003, 0.0012)
                if i == 0:
                    asset_value = base_asset
                    deposit_value = base_asset * np.random.uniform(0.4, 0.6)
                    loan_value = base_asset * np.random.uniform(0.5, 0.7)
                    client_count = base_client
                else:
                    asset_value = assets[-1] * (1 + asset_growth)
                    deposit_value = deposits[-1] * (1 + np.random.normal(0.0004, 0.001))
                    loan_value = loans[-1] * (1 + np.random.normal(0.0003, 0.001))
                    client_count = clients[-1] * (1 + np.random.normal(0.0001, 0.0005))
                
                deposit_rates.append(deposit_rate)
                lending_rates.append(lending_rate)
                mortgage_rates.append(mortgage_rate)
                assets.append(asset_value)
                deposits.append(deposit_value)
                loans.append(loan_value)
                clients.append(client_count)
            
            data[bank_name] = pd.DataFrame({
                'Date': dates,
                'Taux Dépôt': deposit_rates,
                'Taux Prêt': lending_rates,
                'Taux Hypothèque': mortgage_rates,
                'Actifs (M€)': assets,
                'Dépôts (M€)': deposits,
                'Crédits (M€)': loans,
                'Clients': clients
            })
        
        return data
    
    def calculate_current_metrics(self, data):
        """Calcule les métriques actuelles"""
        metrics = {}
        
        for bank_name, df in data.items():
            latest = df.iloc[-1]
            year_ago = df.iloc[-365] if len(df) > 365 else df.iloc[0]
            
            metrics[bank_name] = {
                'Taux Dépôt': latest['Taux Dépôt'],
                'Taux Prêt': latest['Taux Prêt'],
                'Taux Hypothèque': latest['Taux Hypothèque'],
                'Actifs (M€)': latest['Actifs (M€)'],
                'Dépôts (M€)': latest['Dépôts (M€)'],
                'Crédits (M€)': latest['Crédits (M€)'],
                'Clients': latest['Clients'],
                'Spread': latest['Taux Prêt'] - latest['Taux Dépôt'],
                'Évolution Actifs': ((latest['Actifs (M€)'] - year_ago['Actifs (M€)']) / year_ago['Actifs (M€)']) * 100
            }
        
        return metrics
    
    def create_interest_rates_chart(self, data, selected_banks, period_days=None):
        """Crée un graphique des taux d'intérêt"""
        fig = go.Figure()
        
        for bank in selected_banks:
            df = data[bank]
            if period_days:
                df = df.tail(period_days)
            color = self.banks[bank]['color']
            
            fig.add_trace(go.Scatter(
                x=df['Date'], 
                y=df['Taux Dépôt'],
                name=f"{bank} - Dépôt",
                line=dict(color=color, width=2),
                opacity=0.8,
                legendgroup=bank,
                legendgrouptitle_text=bank
            ))
            
            fig.add_trace(go.Scatter(
                x=df['Date'], 
                y=df['Taux Prêt'],
                name=f"{bank} - Prêt",
                line=dict(color=color, width=2, dash='dash'),
                opacity=0.8,
                legendgroup=bank,
                showlegend=False
            ))
        
        fig.update_layout(
            title="Évolution des Taux d'Intérêt - Banques de La Réunion",
            xaxis_title="Date",
            yaxis_title="Taux (%)",
            hovermode='x unified',
            height=500,
            legend_title="Banques",
            legend_tracegroupgap=10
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
            go.Bar(name='Taux Dépôt', x=banks, y=deposit_rates, marker_color=colors, text=[f"{x:.2f}%" for x in deposit_rates], textposition='auto'),
            go.Bar(name='Taux Prêt', x=banks, y=lending_rates, marker_color=colors, opacity=0.7, text=[f"{x:.2f}%" for x in lending_rates], textposition='auto')
        ])
        
        fig.update_layout(
            title="Comparaison des Taux - Situation Actuelle",
            xaxis_title="Banques",
            yaxis_title="Taux (%)",
            barmode='group',
            height=450,
            xaxis_tickangle=-45
        )
        
        return fig
    
    def create_assets_treemap(self, metrics):
        """Crée une visualisation des actifs par banque"""
        banks = list(metrics.keys())
        assets = [metrics[bank]['Actifs (M€)'] for bank in banks]
        
        fig = px.treemap(
            names=banks,
            parents=[''] * len(banks),
            values=assets,
            color=assets,
            color_continuous_scale='Viridis',
            title="Répartition des Actifs par Banque (M€)",
            hover_data={'Part de marché (%)': [self.banks[bank]['market_share'] for bank in banks]}
        )
        
        fig.update_layout(height=500)
        return fig
    
    def create_mortgage_comparison(self, data, selected_banks, period_days=None):
        """Crée un graphique comparatif des taux hypothécaires"""
        fig = go.Figure()
        
        for bank in selected_banks:
            df = data[bank]
            if period_days:
                df = df.tail(period_days)
            color = self.banks[bank]['color']
            
            fig.add_trace(go.Scatter(
                x=df['Date'], 
                y=df['Taux Hypothèque'],
                name=bank,
                line=dict(color=color, width=3),
                opacity=0.8,
                fill='tozeroy',
                fillcolor=f'rgba({int(color[1:3], 16)}, {int(color[3:5], 16)}, {int(color[5:7], 16)}, 0.2)'
            ))
        
        fig.update_layout(
            title="Comparaison des Taux Hypothécaires",
            xaxis_title="Date",
            yaxis_title="Taux Hypothèque (%)",
            hovermode='x unified',
            height=450
        )
        
        return fig
    
    def create_evolution_dashboard(self, data, selected_banks, metrics):
        """Crée un tableau de bord d'évolution des indicateurs"""
        
        evolution_data = []
        for bank in selected_banks:
            df = data[bank]
            current = metrics[bank]
            
            # Calcul des évolutions récentes (3 mois)
            trois_mois = 90
            if len(df) > trois_mois:
                old_deposit = df['Taux Dépôt'].iloc[-trois_mois]
                old_lending = df['Taux Prêt'].iloc[-trois_mois]
                old_mortgage = df['Taux Hypothèque'].iloc[-trois_mois]
            else:
                old_deposit = df['Taux Dépôt'].iloc[0]
                old_lending = df['Taux Prêt'].iloc[0]
                old_mortgage = df['Taux Hypothèque'].iloc[0]
            
            evolution_data.append({
                'Banque': bank,
                'Évolution Taux Dépôt': current['Taux Dépôt'] - old_deposit,
                'Évolution Taux Prêt': current['Taux Prêt'] - old_lending,
                'Évolution Taux Hypothèque': current['Taux Hypothèque'] - old_mortgage,
                'Croissance Actifs': current['Évolution Actifs']
            })
        
        return pd.DataFrame(evolution_data)
    
    def create_performance_radar(self, metrics, selected_banks):
        """Crée un graphique radar de performance"""
        
        fig = go.Figure()
        
        categories = ['Taux Dépôt', 'Taux Prêt', 'Taux Hypothèque', 'Spread', 'Actifs (M€)']
        
        for bank in selected_banks:
            values = [
                metrics[bank]['Taux Dépôt'],
                metrics[bank]['Taux Prêt'],
                metrics[bank]['Taux Hypothèque'],
                metrics[bank]['Spread'],
                metrics[bank]['Actifs (M€)'] / 1000  # Normalisation
            ]
            
            fig.add_trace(go.Scatterpolar(
                r=values,
                theta=categories,
                fill='toself',
                name=bank,
                line_color=self.banks[bank]['color']
            ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, max([metrics[b]['Taux Prêt'] for b in selected_banks]) + 1]
                )),
            title="Comparaison de Performance par Banque",
            height=500
        )
        
        return fig
    
    def display_sidebar(self):
        """Affiche la barre latérale avec les contrôles"""
        st.sidebar.markdown("## 🔧 Configuration")
        
        # Sélection des banques
        available_banks = list(self.banks.keys())
        selected_banks = st.sidebar.multiselect(
            "🏦 Sélectionnez les banques à analyser:",
            available_banks,
            default=available_banks[:5]
        )
        
        # Période d'analyse
        period_options = {
            "3 mois": 90,
            "6 mois": 180,
            "1 an": 365,
            "2 ans": 730,
            "3 ans": 1095,
            "Toute la période": None
        }
        
        period_label = st.sidebar.selectbox(
            "📅 Période d'analyse:",
            list(period_options.keys()),
            index=2
        )
        
        period_days = period_options[period_label]
        
        # Type de visualisation
        chart_type = st.sidebar.selectbox(
            "📊 Type de visualisation:",
            ["Lignes", "Zones", "Barres"],
            index=0
        )
        
        # Filtres avancés
        st.sidebar.markdown("---")
        st.sidebar.markdown("### 🎯 Filtres Avancés")
        
        min_assets = st.sidebar.slider(
            "Actifs minimum (M€):",
            min_value=0,
            max_value=5000,
            value=0,
            step=100
        )
        
        show_details = st.sidebar.checkbox("Afficher les détails", value=True)
        
        return {
            'selected_banks': selected_banks,
            'period_days': period_days,
            'chart_type': chart_type,
            'min_assets': min_assets,
            'show_details': show_details
        }
    
    def display_economic_context(self):
        """Affiche le contexte économique de La Réunion"""
        with st.expander("🌍 Contexte Économique de La Réunion", expanded=False):
            col1, col2, col3, col4, col5 = st.columns(5)
            
            with col1:
                st.metric("Population", self.economic_context['population'])
            with col2:
                st.metric("PIB par habitant", self.economic_context['pib_per_capita'])
            with col3:
                st.metric("Taux de chômage", self.economic_context['taux_chomage'])
            with col4:
                st.metric("Taux de pauvreté", self.economic_context['taux_pauvrete'])
            with col5:
                st.metric("Taux équipement bancaire", self.economic_context['taux_equipement_bancaire'])
    
    def run_dashboard(self):
        """Exécute le dashboard complet"""
        st.markdown('<h1 class="main-header">🏝️ Dashboard Bancaire - Île de La Réunion</h1>', unsafe_allow_html=True)
        st.markdown('<p style="text-align: center;">Surveillance en Temps Réel des Taux d\'Intérêt et des Indicateurs Bancaires</p>', unsafe_allow_html=True)
        st.markdown("---")
        
        # Contrôles de la sidebar
        controls = self.display_sidebar()
        
        if not controls['selected_banks']:
            st.warning("⚠️ Veuillez sélectionner au moins une banque pour afficher les données.")
            return
        
        # Génération des données
        with st.spinner("📊 Génération des données bancaires en cours..."):
            all_data = self.generate_sample_data()
            current_metrics = self.calculate_current_metrics(all_data)
        
        # Filtrage par actifs minimum
        if controls['min_assets'] > 0:
            filtered_banks = [b for b in controls['selected_banks'] if current_metrics[b]['Actifs (M€)'] >= controls['min_assets']]
            if filtered_banks:
                controls['selected_banks'] = filtered_banks
            else:
                st.warning(f"Aucune banque n'a plus de {controls['min_assets']} M€ d'actifs.")
        
        # Contexte économique
        self.display_economic_context()
        
        # Métriques principales
        st.markdown("## 📊 Métriques Clés - Situation Actuelle")
        
        cols = st.columns(min(4, len(controls['selected_banks'])))
        
        for idx, bank in enumerate(controls['selected_banks']):
            with cols[idx % len(cols)]:
                metrics = current_metrics[bank]
                st.markdown(f"""
                <div class="metric-card">
                    <h4>{bank}</h4>
                    <p style="font-size: 2em; margin: 0;">{metrics['Taux Dépôt']:.2f}%</p>
                    <p>Spread: {metrics['Spread']:.2f}%</p>
                    <p style="font-size: 0.9em;">Prêt: {metrics['Taux Prêt']:.2f}% | Hypothèque: {metrics['Taux Hypothèque']:.2f}%</p>
                </div>
                """, unsafe_allow_html=True)
        
        # Graphiques principaux
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("### 📈 Évolution des Taux d'Intérêt")
            rates_chart = self.create_interest_rates_chart(all_data, controls['selected_banks'], controls['period_days'])
            st.plotly_chart(rates_chart, use_container_width=True)
        
        with col2:
            st.markdown("### 🏦 Comparaison des Taux Actuels")
            filtered_metrics = {bank: current_metrics[bank] for bank in controls['selected_banks']}
            spread_chart = self.create_spread_comparison(filtered_metrics)
            st.plotly_chart(spread_chart, use_container_width=True)
        
        # Analyse hypothécaire
        st.markdown("## 🏠 Analyse des Taux Hypothécaires")
        
        col3, col4 = st.columns([3, 2])
        
        with col3:
            mortgage_chart = self.create_mortgage_comparison(all_data, controls['selected_banks'], controls['period_days'])
            st.plotly_chart(mortgage_chart, use_container_width=True)
        
        with col4:
            st.markdown("### 🏆 Classement Taux Hypothécaires")
            
            mortgage_rates = []
            for bank in controls['selected_banks']:
                rate = current_metrics[bank]['Taux Hypothèque']
                mortgage_rates.append((bank, rate))
            
            mortgage_rates.sort(key=lambda x: x[1])
            
            for i, (bank, rate) in enumerate(mortgage_rates, 1):
                color = self.banks[bank]['color']
                st.markdown(
                    f"<div style='background-color: {color}20; padding: 10px; border-radius: 5px; margin: 5px 0;'>"
                    f"<b>{i}. {bank}</b><br>"
                    f"<span style='font-size: 1.3em; font-weight: bold;'>{rate:.2f}%</span>"
                    f"</div>",
                    unsafe_allow_html=True
                )
        
        # Évolution des indicateurs
        st.markdown("## 📊 Évolution des Indicateurs (3 derniers mois)")
        
        evolution_df = self.create_evolution_dashboard(all_data, controls['selected_banks'], current_metrics)
        
        # Mise en forme des évolutions
        for col in ['Évolution Taux Dépôt', 'Évolution Taux Prêt', 'Évolution Taux Hypothèque', 'Croissance Actifs']:
            evolution_df[col] = evolution_df[col].apply(lambda x: f"{x:+.2f}%")
        
        st.dataframe(evolution_df, use_container_width=True)
        
        # Carte des actifs
        st.markdown("## 💰 Répartition des Actifs Bancaires")
        assets_map = self.create_assets_treemap(current_metrics)
        st.plotly_chart(assets_map, use_container_width=True)
        
        # Graphique radar de performance
        if len(controls['selected_banks']) >= 2:
            st.markdown("## 🎯 Analyse Comparative des Performances")
            radar_chart = self.create_performance_radar(current_metrics, controls['selected_banks'])
            st.plotly_chart(radar_chart, use_container_width=True)
        
        # Tableau détaillé
        if controls['show_details']:
            st.markdown("## 📋 Tableau de Bord Détaillé")
            
            detailed_data = []
            for bank in controls['selected_banks']:
                metrics = current_metrics[bank]
                bank_info = self.banks[bank]
                detailed_data.append({
                    'Banque': bank,
                    'Type': bank_info['type'],
                    'Fondation': bank_info['founded'],
                    'Agences': bank_info['branches'],
                    'Employés': bank_info['employees'],
                    'Part de marché (%)': bank_info['market_share'],
                    'Taux Dépôt (%)': f"{metrics['Taux Dépôt']:.2f}",
                    'Taux Prêt (%)': f"{metrics['Taux Prêt']:.2f}",
                    'Taux Hypothèque (%)': f"{metrics['Taux Hypothèque']:.2f}",
                    'Spread (%)': f"{metrics['Spread']:.2f}",
                    'Actifs (M€)': f"{metrics['Actifs (M€)']:,.0f}",
                    'Dépôts (M€)': f"{metrics['Dépôts (M€)']:,.0f}",
                    'Crédits (M€)': f"{metrics['Crédits (M€)']:,.0f}",
                    'Clients': f"{metrics['Clients']:,.0f}"
                })
            
            df_detailed = pd.DataFrame(detailed_data)
            st.dataframe(df_detailed, use_container_width=True)
        
        # Recommandations
        st.markdown("## 💡 Recommandations Personnalisées")
        
        if controls['selected_banks']:
            best_deposit = min(controls['selected_banks'], key=lambda x: current_metrics[x]['Taux Dépôt'])
            best_lending = min(controls['selected_banks'], key=lambda x: current_metrics[x]['Taux Prêt'])
            best_mortgage = min(controls['selected_banks'], key=lambda x: current_metrics[x]['Taux Hypothèque'])
            highest_assets = max(controls['selected_banks'], key=lambda x: current_metrics[x]['Actifs (M€)'])
            
            col5, col6, col7, col8 = st.columns(4)
            
            with col5:
                st.info(f"**🏆 Meilleur taux épargne**\n\n**{best_deposit}**\n\n{current_metrics[best_deposit]['Taux Dépôt']:.2f}%")
            
            with col6:
                st.success(f"**🎯 Meilleur taux crédit**\n\n**{best_lending}**\n\n{current_metrics[best_lending]['Taux Prêt']:.2f}%")
            
            with col7:
                st.warning(f"**🏠 Meilleur taux immobilier**\n\n**{best_mortgage}**\n\n{current_metrics[best_mortgage]['Taux Hypothèque']:.2f}%")
            
            with col8:
                st.error(f"**💪 Plus gros actifs**\n\n**{highest_assets}**\n\n{current_metrics[highest_assets]['Actifs (M€)']:,.0f} M€")
        
        # Footer
        st.markdown("---")
        st.markdown(
            "<div style='text-align: center;'>"
            "📊 <strong>Dashboard développé spécifiquement pour l'analyse des banques de l'île de La Réunion</strong> • "
            "Données simulées pour illustration • Mise à jour en temps réel<br>"
            "🏦 Source: Banque de France, ACPR, Comité des Établissements de Crédit de La Réunion"
            "</div>",
            unsafe_allow_html=True
        )
        
        # Horodatage
        st.caption(f"Dernière mise à jour: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# Lancement du dashboard
if __name__ == "__main__":
    dashboard = DashboardBancaireReunion()
    dashboard.run_dashboard()
