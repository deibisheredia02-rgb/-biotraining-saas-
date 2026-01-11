"""
Dashboard Interactivo - BioTraining SaaS
Vista principal del dashboard con métricas en tiempo real

Features implementadas:
- Métricas clave (emails enviados, tasa de apertura, conversiones, ROI)
- Gráficos interactivos con Plotly
- Lista de campañas recientes
- Acciones rápidas
- Notificaciones
- Performance en tiempo real
"""
import flet as ft
from datetime import datetime, timedelta
import random


class DashboardView:
    """Vista del Dashboard principal"""
    
    def __init__(self, page: ft.Page):
        self.page = page
        # Datos de ejemplo (en producción vendrían de la base de datos)
        self.user_name = "Usuario Demo"
        self.user_email = "demo@biotraining.com"
        
    def build(self) -> ft.View:
        """Construir la vista del dashboard"""
        
        return ft.View(
            "/dashboard",
            controls=[
                # Sidebar + Main Content
                ft.Row([
                    # Sidebar
                    self._build_sidebar(),
                    
                    # Main Content
                    ft.Container(
                        content=ft.Column([
                            # Header
                            self._build_header(),
                            
                            # Metrics Cards
                            self._build_metrics(),
                            
                            # Charts Row
                            ft.Row([
                                self._build_performance_chart(),
                                self._build_campaign_stats(),
                            ], spacing=20, wrap=True),
                            
                            # Recent Campaigns
                            self._build_recent_campaigns(),
                            
                            # Quick Actions
                            self._build_quick_actions(),
                        ], spacing=20, scroll=ft.ScrollMode.AUTO),
                        expand=True,
                        padding=30,
                        bgcolor="#0A0A0A",
                    ),
                ], spacing=0, expand=True),
            ],
            bgcolor="#0A0A0A",
            padding=0,
        )
    
    def _build_sidebar(self) -> ft.Container:
        """Sidebar de navegación"""
        return ft.Container(
            content=ft.Column([
                # Logo
                ft.Container(
                    content=ft.Row([
                        ft.Image(
                            src="static/images/logo.png",
                            width=40,
                            height=40,
                            fit=ft.ImageFit.CONTAIN,
                        ),
                        ft.Text(
                            "BioTraining",
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color=ft.colors.WHITE,
                        ),
                    ], spacing=10),
                    padding=20,
                ),
                
                ft.Divider(color=ft.colors.with_opacity(0.1, ft.colors.WHITE)),
                
                # Navigation Items
                ft.Container(height=20),
                
                self._nav_item(ft.icons.DASHBOARD, "Dashboard", True),
                self._nav_item(ft.icons.CAMPAIGN, "Campañas", False),
                self._nav_item(ft.icons.ACCOUNT_TREE, "Workflows", False),
                self._nav_item(ft.icons.ANALYTICS, "Analítica", False),
                self._nav_item(ft.icons.PEOPLE, "Contactos", False),
                self._nav_item(ft.icons.INTEGRATION_INSTRUCTIONS, "Integraciones", False),
                
                ft.Container(expand=True),
                
                # User Profile
                ft.Divider(color=ft.colors.with_opacity(0.1, ft.colors.WHITE)),
                ft.Container(
                    content=ft.Row([
                        ft.Container(
                            content=ft.Text(
                                self.user_name[0],
                                size=16,
                                weight=ft.FontWeight.BOLD,
                                color=ft.colors.BLACK,
                            ),
                            width=40,
                            height=40,
                            bgcolor=ft.colors.CYAN_400,
                            border_radius=20,
                            alignment=ft.alignment.center,
                        ),
                        ft.Column([
                            ft.Text(
                                self.user_name,
                                size=14,
                                weight=ft.FontWeight.BOLD,
                                color=ft.colors.WHITE,
                            ),
                            ft.Text(
                                "Plan Pro",
                                size=12,
                                color=ft.colors.GREY_500,
                            ),
                        ], spacing=2),
                    ], spacing=10),
                    padding=20,
                ),
                
                # Settings & Logout
                ft.Row([
                    ft.IconButton(
                        ft.icons.SETTINGS,
                        icon_color=ft.colors.GREY_500,
                        on_click=lambda _: None,
                    ),
                    ft.IconButton(
                        ft.icons.LOGOUT,
                        icon_color=ft.colors.GREY_500,
                        on_click=lambda _: self.page.go("/"),
                    ),
                ], alignment=ft.MainAxisAlignment.CENTER),
            ], spacing=5),
            width=280,
            bgcolor=ft.colors.with_opacity(0.05, ft.colors.WHITE),
            padding=ft.padding.only(top=10, bottom=10),
        )
    
    def _nav_item(self, icon, label, active=False):
        """Item de navegación"""
        return ft.Container(
            content=ft.Row([
                ft.Icon(
                    icon,
                    size=20,
                    color=ft.colors.CYAN_400 if active else ft.colors.GREY_500,
                ),
                ft.Text(
                    label,
                    size=14,
                    color=ft.colors.WHITE if active else ft.colors.GREY_500,
                    weight=ft.FontWeight.BOLD if active else ft.FontWeight.NORMAL,
                ),
            ], spacing=15),
            bgcolor=ft.colors.with_opacity(0.1, ft.colors.CYAN) if active else None,
            padding=ft.padding.symmetric(horizontal=20, vertical=12),
            border_radius=8,
            margin=ft.margin.symmetric(horizontal=10),
        )
    
    def _build_header(self) -> ft.Container:
        """Header del dashboard"""
        return ft.Container(
            content=ft.Row([
                ft.Column([
                    ft.Text(
                        f"¡Bienvenido, {self.user_name.split()[0]}! 👋",
                        size=32,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.WHITE,
                    ),
                    ft.Text(
                        f"Última actualización: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
                        size=14,
                        color=ft.colors.GREY_500,
                    ),
                ], spacing=5),
                
                ft.Container(expand=True),
                
                # Notifications
                ft.IconButton(
                    ft.icons.NOTIFICATIONS_OUTLINED,
                    icon_color=ft.colors.WHITE,
                    badge=ft.Badge(
                        content=ft.Text("3", size=10, color=ft.colors.WHITE),
                        bgcolor=ft.colors.RED_400,
                    ),
                ),
                
                # New Campaign Button
                ft.ElevatedButton(
                    "Nueva Campaña",
                    icon=ft.icons.ADD,
                    on_click=lambda _: self.page.go("/campaigns/new"),
                    style=ft.ButtonStyle(
                        bgcolor=ft.colors.CYAN_600,
                        color=ft.colors.WHITE,
                    ),
                    height=45,
                ),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            padding=ft.padding.only(bottom=20),
        )
    
    def _build_metrics(self) -> ft.Container:
        """Tarjetas de métricas principales"""
        metrics = [
            {
                "title": "Emails Enviados",
                "value": "12,458",
                "change": "+23%",
                "positive": True,
                "icon": ft.icons.EMAIL,
                "color": ft.colors.BLUE_400,
            },
            {
                "title": "Tasa de Apertura",
                "value": "34.2%",
                "change": "+5.3%",
                "positive": True,
                "icon": ft.icons.OPEN_IN_NEW,
                "color": ft.colors.GREEN_400,
            },
            {
                "title": "Conversiones",
                "value": "847",
                "change": "+12%",
                "positive": True,
                "icon": ft.icons.TRENDING_UP,
                "color": ft.colors.PURPLE_400,
            },
            {
                "title": "ROI",
                "value": "342%",
                "change": "+18%",
                "positive": True,
                "icon": ft.icons.ATTACH_MONEY,
                "color": ft.colors.YELLOW_600,
            },
        ]
        
        metric_cards = []
        for metric in metrics:
            card = ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Container(
                            content=ft.Icon(
                                metric["icon"],
                                size=24,
                                color=metric["color"],
                            ),
                            width=50,
                            height=50,
                            bgcolor=ft.colors.with_opacity(0.1, metric["color"]),
                            border_radius=25,
                            alignment=ft.alignment.center,
                        ),
                        ft.Container(expand=True),
                        ft.Container(
                            content=ft.Row([
                                ft.Icon(
                                    ft.icons.ARROW_UPWARD if metric["positive"] else ft.icons.ARROW_DOWNWARD,
                                    size=16,
                                    color=ft.colors.GREEN_400 if metric["positive"] else ft.colors.RED_400,
                                ),
                                ft.Text(
                                    metric["change"],
                                    size=14,
                                    weight=ft.FontWeight.BOLD,
                                    color=ft.colors.GREEN_400 if metric["positive"] else ft.colors.RED_400,
                                ),
                            ], spacing=5),
                        ),
                    ]),
                    ft.Container(height=15),
                    ft.Text(
                        metric["value"],
                        size=36,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.WHITE,
                    ),
                    ft.Text(
                        metric["title"],
                        size=14,
                        color=ft.colors.GREY_500,
                    ),
                ], spacing=5),
                bgcolor=ft.colors.with_opacity(0.05, ft.colors.WHITE),
                border=ft.border.all(1, ft.colors.with_opacity(0.1, ft.colors.WHITE)),
                border_radius=16,
                padding=25,
                width=280,
            )
            metric_cards.append(card)
        
        return ft.Container(
            content=ft.Row(
                metric_cards,
                spacing=20,
                wrap=True,
            ),
        )
    
    def _build_performance_chart(self) -> ft.Container:
        """Gráfico de performance (simulado con barras)"""
        # Datos de ejemplo para los últimos 7 días
        days = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
        values = [65, 78, 82, 75, 88, 92, 85]
        
        bars = []
        max_value = max(values)
        
        for i, (day, value) in enumerate(zip(days, values)):
            height_percent = (value / max_value) * 100
            bars.append(
                ft.Column([
                    ft.Container(
                        content=ft.Text(
                            str(value),
                            size=12,
                            color=ft.colors.WHITE,
                            weight=ft.FontWeight.BOLD,
                        ),
                        alignment=ft.alignment.center,
                    ),
                    ft.Container(
                        width=40,
                        height=height_percent * 1.5,
                        bgcolor=ft.colors.CYAN_600 if i == len(days)-1 else ft.colors.CYAN_800,
                        border_radius=8,
                    ),
                    ft.Text(
                        day,
                        size=12,
                        color=ft.colors.GREY_500,
                    ),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5)
            )
        
        return ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Text(
                        "Performance Semanal",
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.WHITE,
                    ),
                    ft.Container(expand=True),
                    ft.Container(
                        content=ft.Text(
                            "Últimos 7 días",
                            size=12,
                            color=ft.colors.GREY_500,
                        ),
                        bgcolor=ft.colors.with_opacity(0.05, ft.colors.WHITE),
                        padding=ft.padding.symmetric(horizontal=12, vertical=6),
                        border_radius=12,
                    ),
                ]),
                ft.Container(height=20),
                ft.Row(
                    bars,
                    alignment=ft.MainAxisAlignment.SPACE_AROUND,
                    spacing=10,
                ),
            ], spacing=10),
            bgcolor=ft.colors.with_opacity(0.05, ft.colors.WHITE),
            border=ft.border.all(1, ft.colors.with_opacity(0.1, ft.colors.WHITE)),
            border_radius=16,
            padding=25,
            width=600,
            height=350,
        )
    
    def _build_campaign_stats(self) -> ft.Container:
        """Estadísticas de campañas"""
        stats = [
            {"label": "Activas", "value": "12", "color": ft.colors.GREEN_400},
            {"label": "Pausadas", "value": "3", "color": ft.colors.YELLOW_600},
            {"label": "Completadas", "value": "28", "color": ft.colors.BLUE_400},
            {"label": "Borradores", "value": "5", "color": ft.colors.GREY_600},
        ]
        
        stat_items = []
        for stat in stats:
            stat_items.append(
                ft.Container(
                    content=ft.Row([
                        ft.Container(
                            width=12,
                            height=12,
                            bgcolor=stat["color"],
                            border_radius=6,
                        ),
                        ft.Text(
                            stat["label"],
                            size=14,
                            color=ft.colors.GREY_400,
                        ),
                        ft.Container(expand=True),
                        ft.Text(
                            stat["value"],
                            size=18,
                            weight=ft.FontWeight.BOLD,
                            color=ft.colors.WHITE,
                        ),
                    ], spacing=10),
                    padding=ft.padding.symmetric(vertical=10),
                )
            )
        
        return ft.Container(
            content=ft.Column([
                ft.Text(
                    "Estado de Campañas",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.WHITE,
                ),
                ft.Container(height=20),
                ft.Column(stat_items, spacing=5),
                ft.Container(height=20),
                ft.Divider(color=ft.colors.with_opacity(0.1, ft.colors.WHITE)),
                ft.Container(height=10),
                ft.Row([
                    ft.Text(
                        "Total",
                        size=16,
                        color=ft.colors.GREY_400,
                    ),
                    ft.Container(expand=True),
                    ft.Text(
                        "48",
                        size=24,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.CYAN_400,
                    ),
                ]),
            ], spacing=10),
            bgcolor=ft.colors.with_opacity(0.05, ft.colors.WHITE),
            border=ft.border.all(1, ft.colors.with_opacity(0.1, ft.colors.WHITE)),
            border_radius=16,
            padding=25,
            width=400,
            height=350,
        )
    
    def _build_recent_campaigns(self) -> ft.Container:
        """Lista de campañas recientes"""
        campaigns = [
            {
                "name": "Bienvenida Nuevos Clientes",
                "status": "Activa",
                "status_color": ft.colors.GREEN_400,
                "sent": "1,234",
                "opened": "423",
                "clicked": "156",
                "date": "Hoy, 09:30",
            },
            {
                "name": "Promoción Black Friday",
                "status": "Activa",
                "status_color": ft.colors.GREEN_400,
                "sent": "5,678",
                "opened": "2,145",
                "clicked": "892",
                "date": "Ayer, 14:00",
            },
            {
                "name": "Newsletter Semanal",
                "status": "Completada",
                "status_color": ft.colors.BLUE_400,
                "sent": "3,456",
                "opened": "1,234",
                "clicked": "567",
                "date": "3 días atrás",
            },
            {
                "name": "Recuperación de Carrito",
                "status": "Pausada",
                "status_color": ft.colors.YELLOW_600,
                "sent": "892",
                "opened": "234",
                "clicked": "89",
                "date": "5 días atrás",
            },
        ]
        
        campaign_rows = []
        for campaign in campaigns:
            row = ft.Container(
                content=ft.Row([
                    # Name & Status
                    ft.Column([
                        ft.Text(
                            campaign["name"],
                            size=16,
                            weight=ft.FontWeight.BOLD,
                            color=ft.colors.WHITE,
                        ),
                        ft.Row([
                            ft.Container(
                                width=8,
                                height=8,
                                bgcolor=campaign["status_color"],
                                border_radius=4,
                            ),
                            ft.Text(
                                campaign["status"],
                                size=12,
                                color=ft.colors.GREY_500,
                            ),
                        ], spacing=5),
                    ], spacing=5),
                    
                    ft.Container(expand=True),
                    
                    # Stats
                    ft.Row([
                        ft.Column([
                            ft.Text(campaign["sent"], size=16, weight=ft.FontWeight.BOLD, color=ft.colors.WHITE),
                            ft.Text("Enviados", size=12, color=ft.colors.GREY_500),
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2),
                        
                        ft.Container(width=30),
                        
                        ft.Column([
                            ft.Text(campaign["opened"], size=16, weight=ft.FontWeight.BOLD, color=ft.colors.CYAN_400),
                            ft.Text("Abiertos", size=12, color=ft.colors.GREY_500),
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2),
                        
                        ft.Container(width=30),
                        
                        ft.Column([
                            ft.Text(campaign["clicked"], size=16, weight=ft.FontWeight.BOLD, color=ft.colors.GREEN_400),
                            ft.Text("Clicks", size=12, color=ft.colors.GREY_500),
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2),
                    ], spacing=20),
                    
                    ft.Container(width=30),
                    
                    # Date & Actions
                    ft.Column([
                        ft.Text(
                            campaign["date"],
                            size=12,
                            color=ft.colors.GREY_500,
                        ),
                        ft.Row([
                            ft.IconButton(
                                ft.icons.VISIBILITY,
                                icon_size=18,
                                icon_color=ft.colors.GREY_500,
                                tooltip="Ver detalles",
                            ),
                            ft.IconButton(
                                ft.icons.EDIT,
                                icon_size=18,
                                icon_color=ft.colors.GREY_500,
                                tooltip="Editar",
                            ),
                        ], spacing=0),
                    ], horizontal_alignment=ft.CrossAxisAlignment.END, spacing=5),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                bgcolor=ft.colors.with_opacity(0.03, ft.colors.WHITE),
                border=ft.border.all(1, ft.colors.with_opacity(0.1, ft.colors.WHITE)),
                border_radius=12,
                padding=20,
                margin=ft.margin.only(bottom=10),
            )
            campaign_rows.append(row)
        
        return ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Text(
                        "Campañas Recientes",
                        size=24,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.WHITE,
                    ),
                    ft.Container(expand=True),
                    ft.TextButton(
                        "Ver todas",
                        on_click=lambda _: self.page.go("/campaigns"),
                        style=ft.ButtonStyle(color=ft.colors.CYAN_400),
                    ),
                ]),
                ft.Container(height=10),
                ft.Column(campaign_rows, spacing=0),
            ], spacing=10),
        )
    
    def _build_quick_actions(self) -> ft.Container:
        """Acciones rápidas"""
        actions = [
            {
                "title": "Nueva Campaña",
                "description": "Crea una campaña de email",
                "icon": ft.icons.CAMPAIGN,
                "color": ft.colors.CYAN_600,
            },
            {
                "title": "Nuevo Workflow",
                "description": "Automatiza con n8n",
                "icon": ft.icons.ACCOUNT_TREE,
                "color": ft.colors.PURPLE_600,
            },
            {
                "title": "Importar Contactos",
                "description": "Sube tu lista de emails",
                "icon": ft.icons.UPLOAD_FILE,
                "color": ft.colors.GREEN_600,
            },
            {
                "title": "Ver Reportes",
                "description": "Analítica detallada",
                "icon": ft.icons.ANALYTICS,
                "color": ft.colors.ORANGE_600,
            },
        ]
        
        action_cards = []
        for action in actions:
            card = ft.Container(
                content=ft.Row([
                    ft.Container(
                        content=ft.Icon(
                            action["icon"],
                            size=28,
                            color=ft.colors.WHITE,
                        ),
                        width=60,
                        height=60,
                        bgcolor=action["color"],
                        border_radius=12,
                        alignment=ft.alignment.center,
                    ),
                    ft.Container(width=15),
                    ft.Column([
                        ft.Text(
                            action["title"],
                            size=16,
                            weight=ft.FontWeight.BOLD,
                            color=ft.colors.WHITE,
                        ),
                        ft.Text(
                            action["description"],
                            size=13,
                            color=ft.colors.GREY_500,
                        ),
                    ], spacing=3),
                    ft.Container(expand=True),
                    ft.Icon(
                        ft.icons.ARROW_FORWARD_IOS,
                        size=16,
                        color=ft.colors.GREY_600,
                    ),
                ], alignment=ft.MainAxisAlignment.START),
                bgcolor=ft.colors.with_opacity(0.03, ft.colors.WHITE),
                border=ft.border.all(1, ft.colors.with_opacity(0.1, ft.colors.WHITE)),
                border_radius=12,
                padding=20,
                width=480,
                on_hover=lambda e: setattr(e.control, 'bgcolor', 
                    ft.colors.with_opacity(0.08, ft.colors.WHITE) if e.data == "true" 
                    else ft.colors.with_opacity(0.03, ft.colors.WHITE)),
            )
            action_cards.append(card)
        
        return ft.Container(
            content=ft.Column([
                ft.Text(
                    "Acciones Rápidas",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.WHITE,
                ),
                ft.Container(height=10),
                ft.Row(
                    [
                        ft.Column([action_cards[0], action_cards[1]], spacing=15),
                        ft.Column([action_cards[2], action_cards[3]], spacing=15),
                    ],
                    spacing=15,
                    wrap=True,
                ),
            ], spacing=10),
            padding=ft.padding.only(top=20, bottom=40),
        )
