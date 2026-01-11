"""
Demo de la Landing Page - Sin dependencias de base de datos
Solo para visualización y testing del diseño
"""
import flet as ft


def main(page: ft.Page):
    """Función principal de la demo"""
    
    # Configuración de la página
    page.title = "BioTraining SaaS - Demo"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.spacing = 0
    page.scroll = ft.ScrollMode.AUTO
    page.bgcolor = "#0A0A0A"
    
    # Tema personalizado
    page.theme = ft.Theme(
        color_scheme_seed=ft.colors.CYAN,
        use_material3=True,
    )
    
    # Navbar
    navbar = ft.Container(
        content=ft.Row([
            # Logo
            ft.Text(
                "BioTraining",
                size=24,
                weight=ft.FontWeight.BOLD,
                color=ft.colors.CYAN_400,
            ),
            
            # Spacer
            ft.Container(expand=True),
            
            # Nav Links
            ft.TextButton("Inicio", style=ft.ButtonStyle(color=ft.colors.WHITE)),
            ft.TextButton("Servicios", style=ft.ButtonStyle(color=ft.colors.WHITE)),
            ft.TextButton("Precios", style=ft.ButtonStyle(color=ft.colors.WHITE)),
            
            # CTA Buttons
            ft.ElevatedButton(
                "Iniciar Sesión",
                style=ft.ButtonStyle(
                    bgcolor=ft.colors.with_opacity(0.1, ft.colors.WHITE),
                    color=ft.colors.WHITE,
                ),
            ),
            ft.ElevatedButton(
                "Empezar Gratis",
                style=ft.ButtonStyle(
                    bgcolor=ft.colors.CYAN_600,
                    color=ft.colors.WHITE,
                ),
            ),
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        padding=20,
        bgcolor=ft.colors.with_opacity(0.05, ft.colors.WHITE),
        blur=10,
    )
    
    # Hero Section
    hero = ft.Container(
        content=ft.Column([
            ft.Container(height=60),
            
            # Título principal
            ft.Text(
                "Automatiza tu Marketing Digital",
                size=56,
                weight=ft.FontWeight.BOLD,
                color=ft.colors.WHITE,
                text_align=ft.TextAlign.CENTER,
            ),
            
            ft.Text(
                "sin Código",
                size=56,
                weight=ft.FontWeight.BOLD,
                color=ft.colors.CYAN_400,
                text_align=ft.TextAlign.CENTER,
            ),
            
            ft.Container(height=20),
            
            # Subtítulo
            ft.Container(
                content=ft.Text(
                    "Plataforma SaaS completa para automatizar email marketing, "
                    "redes sociales, lead nurturing y CRM. Más económico que HubSpot.",
                    size=20,
                    color=ft.colors.GREY_400,
                    text_align=ft.TextAlign.CENTER,
                ),
                width=800,
            ),
            
            ft.Container(height=40),
            
            # CTAs
            ft.Row([
                ft.ElevatedButton(
                    "Ver Planes",
                    icon=ft.icons.ROCKET_LAUNCH,
                    style=ft.ButtonStyle(
                        bgcolor=ft.colors.CYAN_600,
                        color=ft.colors.WHITE,
                        padding=20,
                    ),
                    height=60,
                ),
                ft.OutlinedButton(
                    "Conocer Más",
                    icon=ft.icons.PLAY_CIRCLE_OUTLINE,
                    style=ft.ButtonStyle(
                        color=ft.colors.WHITE,
                        padding=20,
                    ),
                    height=60,
                ),
            ], alignment=ft.MainAxisAlignment.CENTER, spacing=20),
            
            ft.Container(height=60),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER),
        padding=40,
        alignment=ft.alignment.center,
    )
    
    # Features Section
    features = [
        {
            "icon": ft.icons.EMAIL,
            "title": "Email Marketing",
            "description": "Campañas automatizadas con seguimiento en tiempo real"
        },
        {
            "icon": ft.icons.SHARE,
            "title": "Redes Sociales",
            "description": "Programa y publica en todas tus redes desde un solo lugar"
        },
        {
            "icon": ft.icons.PEOPLE,
            "title": "Lead Nurturing",
            "description": "Secuencias automáticas para convertir leads en clientes"
        },
        {
            "icon": ft.icons.INTEGRATION_INSTRUCTIONS,
            "title": "Integración CRM",
            "description": "Conecta con HubSpot, Salesforce y más"
        },
        {
            "icon": ft.icons.ANALYTICS,
            "title": "Reportes Automáticos",
            "description": "Dashboards en tiempo real con métricas clave"
        },
        {
            "icon": ft.icons.ACCOUNT_TREE,
            "title": "Workflows No-Code",
            "description": "Crea automatizaciones sin escribir código"
        },
    ]
    
    feature_cards = []
    for feature in features:
        card = ft.Container(
            content=ft.Column([
                ft.Icon(feature["icon"], size=40, color=ft.colors.CYAN_400),
                ft.Container(height=10),
                ft.Text(
                    feature["title"],
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.WHITE,
                ),
                ft.Text(
                    feature["description"],
                    size=14,
                    color=ft.colors.GREY_400,
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10),
            bgcolor=ft.colors.with_opacity(0.05, ft.colors.WHITE),
            border=ft.border.all(1, ft.colors.with_opacity(0.1, ft.colors.WHITE)),
            border_radius=16,
            padding=30,
            width=350,
            blur=10,
        )
        feature_cards.append(card)
    
    features_section = ft.Container(
        content=ft.Column([
            ft.Text(
                "Todo lo que necesitas",
                size=40,
                weight=ft.FontWeight.BOLD,
                color=ft.colors.WHITE,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Container(height=20),
            ft.Text(
                "Herramientas profesionales de marketing automation",
                size=18,
                color=ft.colors.GREY_400,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Container(height=40),
            
            # Grid de features
            ft.Row(
                feature_cards[:3],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=20,
                wrap=True,
            ),
            ft.Container(height=20),
            ft.Row(
                feature_cards[3:],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=20,
                wrap=True,
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        padding=60,
    )
    
    # Pricing Section
    plans = [
        {
            "name": "Básico",
            "price": "$79",
            "period": "/mes",
            "features": [
                "Dashboard interactivo",
                "5 workflows automatizados",
                "10,000 emails/mes",
                "Métricas básicas",
                "Soporte por email"
            ],
            "highlighted": False
        },
        {
            "name": "Pro",
            "price": "$149",
            "period": "/mes",
            "features": [
                "Todo de Básico +",
                "20 workflows automatizados",
                "50,000 emails/mes",
                "IA predictiva",
                "Integraciones ilimitadas",
                "Soporte prioritario"
            ],
            "highlighted": True
        },
        {
            "name": "Business",
            "price": "$299",
            "period": "/mes",
            "features": [
                "Todo de Pro +",
                "50 workflows automatizados",
                "200,000 emails/mes",
                "White-label",
                "Multi-usuarios",
                "Soporte 24/7"
            ],
            "highlighted": False
        },
    ]
    
    plan_cards = []
    for plan in plans:
        card = ft.Container(
            content=ft.Column([
                ft.Text(
                    plan["name"],
                    size=24,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.WHITE,
                ),
                ft.Container(height=10),
                ft.Row([
                    ft.Text(
                        plan["price"],
                        size=48,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.CYAN_400 if plan["highlighted"] else ft.colors.WHITE,
                    ),
                    ft.Text(
                        plan["period"],
                        size=18,
                        color=ft.colors.GREY_400,
                    ),
                ], alignment=ft.MainAxisAlignment.CENTER),
                ft.Container(height=20),
                ft.Divider(color=ft.colors.with_opacity(0.1, ft.colors.WHITE)),
                ft.Container(height=20),
                
                # Features
                *[ft.Row([
                    ft.Icon(ft.icons.CHECK_CIRCLE, size=20, color=ft.colors.CYAN_400),
                    ft.Text(feature, size=14, color=ft.colors.GREY_300),
                ], spacing=10) for feature in plan["features"]],
                
                ft.Container(height=30),
                ft.ElevatedButton(
                    "Empezar Ahora",
                    style=ft.ButtonStyle(
                        bgcolor=ft.colors.CYAN_600 if plan["highlighted"] else ft.colors.with_opacity(0.1, ft.colors.WHITE),
                        color=ft.colors.WHITE,
                    ),
                    width=200,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=5),
            bgcolor=ft.colors.with_opacity(0.08 if plan["highlighted"] else 0.05, ft.colors.WHITE),
            border=ft.border.all(
                2 if plan["highlighted"] else 1,
                ft.colors.CYAN_600 if plan["highlighted"] else ft.colors.with_opacity(0.1, ft.colors.WHITE)
            ),
            border_radius=16,
            padding=40,
            width=350,
            blur=10,
        )
        plan_cards.append(card)
    
    pricing_section = ft.Container(
        content=ft.Column([
            ft.Text(
                "Precios Transparentes",
                size=40,
                weight=ft.FontWeight.BOLD,
                color=ft.colors.WHITE,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Container(height=20),
            ft.Text(
                "Elige el plan perfecto para tu negocio",
                size=18,
                color=ft.colors.GREY_400,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Container(height=40),
            
            # Plans
            ft.Row(
                plan_cards,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=20,
                wrap=True,
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        padding=60,
        bgcolor=ft.colors.with_opacity(0.02, ft.colors.WHITE),
    )
    
    # Footer
    footer = ft.Container(
        content=ft.Column([
            ft.Divider(color=ft.colors.with_opacity(0.1, ft.colors.WHITE)),
            ft.Container(height=20),
            ft.Row([
                ft.Text(
                    "© 2026 BioTraining Consultores",
                    size=14,
                    color=ft.colors.GREY_500,
                ),
                ft.Container(expand=True),
                ft.TextButton("Términos", style=ft.ButtonStyle(color=ft.colors.GREY_500)),
                ft.TextButton("Privacidad", style=ft.ButtonStyle(color=ft.colors.GREY_500)),
                ft.TextButton("Contacto", style=ft.ButtonStyle(color=ft.colors.GREY_500)),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ]),
        padding=40,
    )
    
    # Agregar todo a la página
    page.add(
        ft.Column([
            navbar,
            hero,
            features_section,
            pricing_section,
            footer,
        ], spacing=0, scroll=ft.ScrollMode.AUTO)
    )


if __name__ == "__main__":
    print("🚀 Iniciando demo de BioTraining Landing Page...")
    print("📱 Abriendo en navegador...")
    
    ft.app(
        target=main,
        view=ft.AppView.WEB_BROWSER,
        port=8080
    )
