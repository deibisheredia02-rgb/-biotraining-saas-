"""
Landing Page Mejorada - BioTraining SaaS
Versión 2.0 con todas las mejoras sugeridas
"""
import flet as ft


class ImprovedLandingView:
    """Vista mejorada de la landing page"""
    
    def __init__(self, page: ft.Page):
        self.page = page
    
    def build(self) -> ft.View:
        """Construir la vista mejorada"""
        
        return ft.View(
            "/",
            controls=[
                # Navbar mejorado
                self._build_navbar(),
                
                # Hero Section mejorado
                self._build_hero(),
                
                # Stats Section (NUEVO)
                self._build_stats(),
                
                # How It Works (NUEVO)
                self._build_how_it_works(),
                
                # Features Section
                self._build_features(),
                
                # Testimonials (NUEVO)
                self._build_testimonials(),
                
                # Pricing Section mejorado
                self._build_pricing(),
                
                # FAQ Section (NUEVO)
                self._build_faq(),
                
                # Final CTA (NUEVO)
                self._build_final_cta(),
                
                # Footer
                self._build_footer(),
            ],
            scroll=ft.ScrollMode.AUTO,
            bgcolor="#0A0A0A",
        )
    
    def _build_navbar(self) -> ft.Container:
        """Navbar mejorado con logo"""
        return ft.Container(
            content=ft.Row([
                # Logo + Brand
                ft.Row([
                    ft.Container(
                        content=ft.Text(
                            "B",
                            size=24,
                            weight=ft.FontWeight.BOLD,
                            color=ft.colors.BLACK,
                        ),
                        width=40,
                        height=40,
                        bgcolor=ft.colors.CYAN_400,
                        border_radius=8,
                        alignment=ft.alignment.center,
                    ),
                    ft.Text(
                        "BioTraining",
                        size=24,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.WHITE,
                    ),
                ], spacing=10),
                
                # Spacer
                ft.Container(expand=True),
                
                # Nav Links (desktop)
                ft.Row([
                    ft.TextButton("Inicio", style=ft.ButtonStyle(color=ft.colors.WHITE)),
                    ft.TextButton("Servicios", style=ft.ButtonStyle(color=ft.colors.WHITE)),
                    ft.TextButton("Precios", style=ft.ButtonStyle(color=ft.colors.WHITE)),
                    ft.TextButton("Contacto", style=ft.ButtonStyle(color=ft.colors.WHITE)),
                ], spacing=5),
                
                # CTA Buttons
                ft.Row([
                    ft.ElevatedButton(
                        "Iniciar Sesión",
                        style=ft.ButtonStyle(
                            bgcolor=ft.colors.with_opacity(0.1, ft.colors.WHITE),
                            color=ft.colors.WHITE,
                        ),
                    ),
                    ft.ElevatedButton(
                        "Prueba Gratis",
                        icon=ft.icons.ROCKET_LAUNCH,
                        style=ft.ButtonStyle(
                            bgcolor=ft.colors.CYAN_600,
                            color=ft.colors.WHITE,
                        ),
                    ),
                ], spacing=10),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            padding=20,
            bgcolor=ft.colors.with_opacity(0.05, ft.colors.WHITE),
            blur=10,
        )
    
    def _build_hero(self) -> ft.Container:
        """Hero section mejorado con badge y social proof"""
        return ft.Container(
            content=ft.Column([
                ft.Container(height=40),
                
                # Badge superior
                ft.Container(
                    content=ft.Row([
                        ft.Icon(ft.icons.TRENDING_UP, size=16, color=ft.colors.CYAN_400),
                        ft.Text(
                            "Ahorra hasta 70% vs. HubSpot",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color=ft.colors.CYAN_400,
                        ),
                    ], spacing=8, alignment=ft.MainAxisAlignment.CENTER),
                    bgcolor=ft.colors.with_opacity(0.1, ft.colors.CYAN),
                    border=ft.border.all(1, ft.colors.CYAN_600),
                    border_radius=20,
                    padding=ft.padding.symmetric(horizontal=20, vertical=8),
                ),
                
                ft.Container(height=30),
                
                # Título principal
                ft.Text(
                    "Automatiza tu Marketing Digital",
                    size=64,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.WHITE,
                    text_align=ft.TextAlign.CENTER,
                ),
                
                ft.Text(
                    "sin Código",
                    size=64,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.CYAN_400,
                    text_align=ft.TextAlign.CENTER,
                ),
                
                ft.Container(height=20),
                
                # Subtítulo
                ft.Container(
                    content=ft.Text(
                        "Plataforma SaaS completa con IA para automatizar email marketing, "
                        "redes sociales, lead nurturing y CRM. Integración nativa con n8n.",
                        size=22,
                        color=ft.colors.GREY_400,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    width=900,
                ),
                
                ft.Container(height=40),
                
                # CTAs
                ft.Row([
                    ft.ElevatedButton(
                        "Empezar Gratis - 14 días",
                        icon=ft.icons.ROCKET_LAUNCH,
                        style=ft.ButtonStyle(
                            bgcolor=ft.colors.CYAN_600,
                            color=ft.colors.WHITE,
                            padding=ft.padding.symmetric(horizontal=30, vertical=20),
                        ),
                        height=65,
                    ),
                    ft.OutlinedButton(
                        "Ver Demo",
                        icon=ft.icons.PLAY_CIRCLE_OUTLINE,
                        style=ft.ButtonStyle(
                            color=ft.colors.WHITE,
                            side=ft.BorderSide(2, ft.colors.WHITE),
                            padding=ft.padding.symmetric(horizontal=30, vertical=20),
                        ),
                        height=65,
                    ),
                ], alignment=ft.MainAxisAlignment.CENTER, spacing=20),
                
                ft.Container(height=20),
                
                # Social proof
                ft.Row([
                    ft.Icon(ft.icons.CHECK_CIRCLE, size=20, color=ft.colors.GREEN_400),
                    ft.Text(
                        "Más de 100+ empresas confían en nosotros",
                        size=14,
                        color=ft.colors.GREY_500,
                    ),
                    ft.Text("•", color=ft.colors.GREY_700),
                    ft.Text(
                        "Sin tarjeta de crédito",
                        size=14,
                        color=ft.colors.GREY_500,
                    ),
                ], alignment=ft.MainAxisAlignment.CENTER, spacing=8),
                
                ft.Container(height=60),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER),
            padding=40,
            alignment=ft.alignment.center,
        )
    
    def _build_stats(self) -> ft.Container:
        """Sección de estadísticas (NUEVO)"""
        stats = [
            {"number": "1,000+", "label": "Campañas Activas"},
            {"number": "50K+", "label": "Emails Enviados/día"},
            {"number": "99.9%", "label": "Uptime Garantizado"},
            {"number": "24/7", "label": "Soporte Disponible"},
        ]
        
        stat_cards = []
        for stat in stats:
            card = ft.Container(
                content=ft.Column([
                    ft.Text(
                        stat["number"],
                        size=48,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.CYAN_400,
                    ),
                    ft.Text(
                        stat["label"],
                        size=16,
                        color=ft.colors.GREY_400,
                        text_align=ft.TextAlign.CENTER,
                    ),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5),
                padding=30,
            )
            stat_cards.append(card)
        
        return ft.Container(
            content=ft.Row(
                stat_cards,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=40,
                wrap=True,
            ),
            padding=60,
            bgcolor=ft.colors.with_opacity(0.03, ft.colors.WHITE),
        )
    
    def _build_how_it_works(self) -> ft.Container:
        """Sección Cómo Funciona (NUEVO)"""
        steps = [
            {
                "number": "1",
                "title": "Conecta tus Herramientas",
                "description": "Integra Gmail, HubSpot, Salesforce y más en minutos",
                "icon": ft.icons.LINK,
            },
            {
                "number": "2",
                "title": "Crea tu Workflow",
                "description": "Diseña automatizaciones sin código con nuestro editor visual",
                "icon": ft.icons.ACCOUNT_TREE,
            },
            {
                "number": "3",
                "title": "Automatiza y Crece",
                "description": "Deja que la IA optimice tus campañas mientras tú te enfocas en crecer",
                "icon": ft.icons.TRENDING_UP,
            },
        ]
        
        step_cards = []
        for step in steps:
            card = ft.Container(
                content=ft.Column([
                    # Número
                    ft.Container(
                        content=ft.Text(
                            step["number"],
                            size=32,
                            weight=ft.FontWeight.BOLD,
                            color=ft.colors.BLACK,
                        ),
                        width=60,
                        height=60,
                        bgcolor=ft.colors.CYAN_400,
                        border_radius=30,
                        alignment=ft.alignment.center,
                    ),
                    ft.Container(height=20),
                    ft.Icon(step["icon"], size=40, color=ft.colors.CYAN_400),
                    ft.Container(height=10),
                    ft.Text(
                        step["title"],
                        size=22,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.WHITE,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Text(
                        step["description"],
                        size=15,
                        color=ft.colors.GREY_400,
                        text_align=ft.TextAlign.CENTER,
                    ),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5),
                bgcolor=ft.colors.with_opacity(0.05, ft.colors.WHITE),
                border=ft.border.all(1, ft.colors.with_opacity(0.1, ft.colors.WHITE)),
                border_radius=16,
                padding=40,
                width=350,
            )
            step_cards.append(card)
        
        return ft.Container(
            content=ft.Column([
                ft.Text(
                    "Cómo Funciona",
                    size=44,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.WHITE,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=20),
                ft.Text(
                    "Empieza a automatizar en 3 simples pasos",
                    size=18,
                    color=ft.colors.GREY_400,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=50),
                ft.Row(
                    step_cards,
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=30,
                    wrap=True,
                ),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=80,
        )
    
    def _build_features(self) -> ft.Container:
        """Sección de características (mejorada)"""
        features = [
            {
                "icon": ft.icons.EMAIL,
                "title": "Email Marketing",
                "description": "Campañas automatizadas con seguimiento en tiempo real y A/B testing"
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
                "description": "Conecta con HubSpot, Salesforce, Pipedrive y más"
            },
            {
                "icon": ft.icons.ANALYTICS,
                "title": "Analítica con IA",
                "description": "Dashboards en tiempo real con predicciones y recomendaciones"
            },
            {
                "icon": ft.icons.ACCOUNT_TREE,
                "title": "Workflows No-Code",
                "description": "Crea automatizaciones complejas sin escribir código"
            },
        ]
        
        feature_cards = []
        for feature in features:
            card = ft.Container(
                content=ft.Column([
                    ft.Container(
                        content=ft.Icon(feature["icon"], size=32, color=ft.colors.CYAN_400),
                        width=70,
                        height=70,
                        bgcolor=ft.colors.with_opacity(0.1, ft.colors.CYAN),
                        border_radius=35,
                        alignment=ft.alignment.center,
                    ),
                    ft.Container(height=15),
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
        
        return ft.Container(
            content=ft.Column([
                ft.Text(
                    "Todo lo que necesitas",
                    size=44,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.WHITE,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=20),
                ft.Text(
                    "Herramientas profesionales de marketing automation en una sola plataforma",
                    size=18,
                    color=ft.colors.GREY_400,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=50),
                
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
            padding=80,
        )
    
    def _build_testimonials(self) -> ft.Container:
        """Sección de testimonios (NUEVO)"""
        testimonials = [
            {
                "quote": "BioTraining nos ayudó a automatizar todo nuestro marketing. Ahorramos 20 horas semanales y aumentamos conversiones en 45%.",
                "name": "María González",
                "role": "CEO, TechStartup",
                "avatar": "M",
            },
            {
                "quote": "La integración con n8n es perfecta. Creamos workflows complejos en minutos. El ROI fue positivo desde el primer mes.",
                "name": "Carlos Ruiz",
                "role": "Marketing Director, EcomPlus",
                "avatar": "C",
            },
            {
                "quote": "Soporte excepcional y plataforma intuitiva. Migramos de HubSpot y ahorramos $500/mes sin perder funcionalidad.",
                "name": "Ana Martínez",
                "role": "Founder, GrowthAgency",
                "avatar": "A",
            },
        ]
        
        testimonial_cards = []
        for testimonial in testimonials:
            card = ft.Container(
                content=ft.Column([
                    # Quote
                    ft.Text(
                        f'"{testimonial["quote"]}"',
                        size=16,
                        color=ft.colors.GREY_300,
                        text_align=ft.TextAlign.CENTER,
                        italic=True,
                    ),
                    ft.Container(height=20),
                    ft.Divider(color=ft.colors.with_opacity(0.1, ft.colors.WHITE)),
                    ft.Container(height=10),
                    # Author
                    ft.Row([
                        ft.Container(
                            content=ft.Text(
                                testimonial["avatar"],
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color=ft.colors.BLACK,
                            ),
                            width=50,
                            height=50,
                            bgcolor=ft.colors.CYAN_400,
                            border_radius=25,
                            alignment=ft.alignment.center,
                        ),
                        ft.Column([
                            ft.Text(
                                testimonial["name"],
                                size=16,
                                weight=ft.FontWeight.BOLD,
                                color=ft.colors.WHITE,
                            ),
                            ft.Text(
                                testimonial["role"],
                                size=14,
                                color=ft.colors.GREY_500,
                            ),
                        ], spacing=2),
                    ], spacing=15),
                ], spacing=10),
                bgcolor=ft.colors.with_opacity(0.05, ft.colors.WHITE),
                border=ft.border.all(1, ft.colors.with_opacity(0.1, ft.colors.WHITE)),
                border_radius=16,
                padding=30,
                width=380,
            )
            testimonial_cards.append(card)
        
        return ft.Container(
            content=ft.Column([
                ft.Text(
                    "Lo que dicen nuestros clientes",
                    size=44,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.WHITE,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=20),
                ft.Row([
                    ft.Icon(ft.icons.STAR, size=24, color=ft.colors.YELLOW_600),
                    ft.Icon(ft.icons.STAR, size=24, color=ft.colors.YELLOW_600),
                    ft.Icon(ft.icons.STAR, size=24, color=ft.colors.YELLOW_600),
                    ft.Icon(ft.icons.STAR, size=24, color=ft.colors.YELLOW_600),
                    ft.Icon(ft.icons.STAR, size=24, color=ft.colors.YELLOW_600),
                    ft.Text("4.9/5", size=18, color=ft.colors.WHITE, weight=ft.FontWeight.BOLD),
                ], alignment=ft.MainAxisAlignment.CENTER, spacing=5),
                ft.Container(height=50),
                ft.Row(
                    testimonial_cards,
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20,
                    wrap=True,
                ),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=80,
            bgcolor=ft.colors.with_opacity(0.02, ft.colors.WHITE),
        )
    
    def _build_pricing(self) -> ft.Container:
        """Sección de precios (mejorada con badge)"""
        plans = [
            {
                "name": "Básico",
                "price": "$79",
                "period": "/mes",
                "description": "Perfecto para empezar",
                "features": [
                    "Dashboard interactivo",
                    "5 workflows automatizados",
                    "10,000 emails/mes",
                    "Métricas básicas",
                    "Soporte por email"
                ],
                "highlighted": False,
                "badge": None,
            },
            {
                "name": "Pro",
                "price": "$149",
                "period": "/mes",
                "description": "Más popular para empresas",
                "features": [
                    "Todo de Básico +",
                    "20 workflows automatizados",
                    "50,000 emails/mes",
                    "IA predictiva",
                    "Integraciones ilimitadas",
                    "Soporte prioritario"
                ],
                "highlighted": True,
                "badge": "MÁS POPULAR",
            },
            {
                "name": "Business",
                "price": "$299",
                "period": "/mes",
                "description": "Para equipos grandes",
                "features": [
                    "Todo de Pro +",
                    "50 workflows automatizados",
                    "200,000 emails/mes",
                    "White-label",
                    "Multi-usuarios",
                    "Soporte 24/7",
                    "Consultoría dedicada"
                ],
                "highlighted": False,
                "badge": None,
            },
        ]
        
        plan_cards = []
        for plan in plans:
            # Badge si existe
            badge_widget = None
            if plan["badge"]:
                badge_widget = ft.Container(
                    content=ft.Text(
                        plan["badge"],
                        size=12,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.WHITE,
                    ),
                    bgcolor=ft.colors.CYAN_600,
                    padding=ft.padding.symmetric(horizontal=12, vertical=6),
                    border_radius=12,
                )
            
            card_content = [
                # Badge (si existe)
                badge_widget if badge_widget else ft.Container(height=28),
                ft.Container(height=10),
                
                ft.Text(
                    plan["name"],
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.WHITE,
                ),
                ft.Text(
                    plan["description"],
                    size=14,
                    color=ft.colors.GREY_500,
                ),
                ft.Container(height=20),
                ft.Row([
                    ft.Text(
                        plan["price"],
                        size=52,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.CYAN_400 if plan["highlighted"] else ft.colors.WHITE,
                    ),
                    ft.Column([
                        ft.Text(
                            plan["period"],
                            size=16,
                            color=ft.colors.GREY_400,
                        ),
                        ft.Text(
                            "por usuario",
                            size=12,
                            color=ft.colors.GREY_600,
                        ),
                    ], spacing=0),
                ], alignment=ft.MainAxisAlignment.CENTER, spacing=5),
                ft.Container(height=30),
                ft.Divider(color=ft.colors.with_opacity(0.1, ft.colors.WHITE)),
                ft.Container(height=20),
            ]
            
            # Features
            for feature in plan["features"]:
                card_content.append(
                    ft.Row([
                        ft.Icon(ft.icons.CHECK_CIRCLE, size=20, color=ft.colors.CYAN_400),
                        ft.Text(feature, size=14, color=ft.colors.GREY_300),
                    ], spacing=10)
                )
            
            card_content.extend([
                ft.Container(height=30),
                ft.ElevatedButton(
                    "Empezar Ahora",
                    style=ft.ButtonStyle(
                        bgcolor=ft.colors.CYAN_600 if plan["highlighted"] else ft.colors.with_opacity(0.1, ft.colors.WHITE),
                        color=ft.colors.WHITE,
                    ),
                    width=250,
                    height=50,
                ),
                ft.Container(height=10),
                ft.Text(
                    "14 días gratis • Sin tarjeta",
                    size=12,
                    color=ft.colors.GREY_600,
                    text_align=ft.TextAlign.CENTER,
                ),
            ])
            
            card = ft.Container(
                content=ft.Column(
                    card_content,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=5
                ),
                bgcolor=ft.colors.with_opacity(0.08 if plan["highlighted"] else 0.05, ft.colors.WHITE),
                border=ft.border.all(
                    2 if plan["highlighted"] else 1,
                    ft.colors.CYAN_600 if plan["highlighted"] else ft.colors.with_opacity(0.1, ft.colors.WHITE)
                ),
                border_radius=20,
                padding=40,
                width=380,
                blur=10,
            )
            plan_cards.append(card)
        
        return ft.Container(
            content=ft.Column([
                ft.Text(
                    "Precios Transparentes",
                    size=44,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.WHITE,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=20),
                ft.Text(
                    "Elige el plan perfecto para tu negocio • Cancela cuando quieras",
                    size=18,
                    color=ft.colors.GREY_400,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=50),
                
                # Plans
                ft.Row(
                    plan_cards,
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=25,
                    wrap=True,
                ),
                
                ft.Container(height=40),
                ft.Text(
                    "¿Necesitas un plan Enterprise? Contáctanos",
                    size=16,
                    color=ft.colors.CYAN_400,
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=80,
        )
    
    def _build_faq(self) -> ft.Container:
        """Sección de FAQ (NUEVO)"""
        faqs = [
            {
                "question": "¿Necesito conocimientos técnicos?",
                "answer": "No. BioTraining está diseñado para ser usado sin código. Nuestro editor visual te permite crear automatizaciones complejas con drag & drop."
            },
            {
                "question": "¿Cómo funciona la integración con n8n?",
                "answer": "BioTraining se conecta directamente con tu instancia de n8n via API. Puedes crear y gestionar workflows desde nuestra interfaz o desde n8n."
            },
            {
                "question": "¿Puedo cancelar en cualquier momento?",
                "answer": "Sí, puedes cancelar tu suscripción en cualquier momento sin penalizaciones. Tus datos estarán disponibles por 30 días después de cancelar."
            },
            {
                "question": "¿Ofrecen soporte en español?",
                "answer": "Sí, todo nuestro soporte está disponible en español. El plan Pro incluye soporte prioritario y Business incluye soporte 24/7."
            },
            {
                "question": "¿Mis datos están seguros?",
                "answer": "Absolutamente. Usamos encriptación SSL, cumplimos con GDPR y realizamos backups diarios. Tus datos nunca se comparten con terceros."
            },
        ]
        
        faq_items = []
        for faq in faqs:
            item = ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Icon(ft.icons.HELP_OUTLINE, size=24, color=ft.colors.CYAN_400),
                        ft.Text(
                            faq["question"],
                            size=18,
                            weight=ft.FontWeight.BOLD,
                            color=ft.colors.WHITE,
                        ),
                    ], spacing=15),
                    ft.Container(height=10),
                    ft.Text(
                        faq["answer"],
                        size=15,
                        color=ft.colors.GREY_400,
                    ),
                ], spacing=5),
                bgcolor=ft.colors.with_opacity(0.05, ft.colors.WHITE),
                border=ft.border.all(1, ft.colors.with_opacity(0.1, ft.colors.WHITE)),
                border_radius=12,
                padding=25,
            )
            faq_items.append(item)
        
        return ft.Container(
            content=ft.Column([
                ft.Text(
                    "Preguntas Frecuentes",
                    size=44,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.WHITE,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=50),
                ft.Column(
                    faq_items,
                    spacing=15,
                ),
                ft.Container(height=30),
                ft.Text(
                    "¿Más preguntas? Contáctanos en soporte@biotraining.com",
                    size=16,
                    color=ft.colors.GREY_500,
                    text_align=ft.TextAlign.CENTER,
                ),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=80,
            width=900,
            alignment=ft.alignment.center,
        )
    
    def _build_final_cta(self) -> ft.Container:
        """CTA final fuerte (NUEVO)"""
        return ft.Container(
            content=ft.Column([
                ft.Text(
                    "¿Listo para automatizar tu marketing?",
                    size=48,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.WHITE,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=20),
                ft.Text(
                    "Únete a más de 100 empresas que ya están creciendo con BioTraining",
                    size=20,
                    color=ft.colors.GREY_400,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=40),
                ft.ElevatedButton(
                    "Empezar Gratis - 14 días de prueba",
                    icon=ft.icons.ROCKET_LAUNCH,
                    style=ft.ButtonStyle(
                        bgcolor=ft.colors.CYAN_600,
                        color=ft.colors.WHITE,
                        padding=ft.padding.symmetric(horizontal=40, vertical=25),
                    ),
                    height=70,
                ),
                ft.Container(height=15),
                ft.Text(
                    "✓ No requiere tarjeta de crédito  •  ✓ Cancela cuando quieras  •  ✓ Soporte en español",
                    size=14,
                    color=ft.colors.GREY_500,
                    text_align=ft.TextAlign.CENTER,
                ),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=100,
            bgcolor=ft.colors.with_opacity(0.1, ft.colors.CYAN),
            border=ft.border.all(1, ft.colors.with_opacity(0.2, ft.colors.CYAN)),
        )
    
    def _build_footer(self) -> ft.Container:
        """Footer mejorado"""
        return ft.Container(
            content=ft.Column([
                ft.Container(height=40),
                ft.Row([
                    # Logo y descripción
                    ft.Column([
                        ft.Row([
                            ft.Container(
                                content=ft.Text(
                                    "B",
                                    size=20,
                                    weight=ft.FontWeight.BOLD,
                                    color=ft.colors.BLACK,
                                ),
                                width=35,
                                height=35,
                                bgcolor=ft.colors.CYAN_400,
                                border_radius=8,
                                alignment=ft.alignment.center,
                            ),
                            ft.Text(
                                "BioTraining",
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color=ft.colors.WHITE,
                            ),
                        ], spacing=10),
                        ft.Container(height=15),
                        ft.Text(
                            "Automatización de marketing\ndigital sin código",
                            size=14,
                            color=ft.colors.GREY_500,
                        ),
                    ], spacing=5),
                    
                    ft.Container(expand=True),
                    
                    # Links
                    ft.Column([
                        ft.Text("Producto", size=16, weight=ft.FontWeight.BOLD, color=ft.colors.WHITE),
                        ft.TextButton("Features", style=ft.ButtonStyle(color=ft.colors.GREY_500)),
                        ft.TextButton("Precios", style=ft.ButtonStyle(color=ft.colors.GREY_500)),
                        ft.TextButton("Integraciones", style=ft.ButtonStyle(color=ft.colors.GREY_500)),
                    ], spacing=5),
                    
                    ft.Column([
                        ft.Text("Empresa", size=16, weight=ft.FontWeight.BOLD, color=ft.colors.WHITE),
                        ft.TextButton("Sobre Nosotros", style=ft.ButtonStyle(color=ft.colors.GREY_500)),
                        ft.TextButton("Blog", style=ft.ButtonStyle(color=ft.colors.GREY_500)),
                        ft.TextButton("Contacto", style=ft.ButtonStyle(color=ft.colors.GREY_500)),
                    ], spacing=5),
                    
                    ft.Column([
                        ft.Text("Legal", size=16, weight=ft.FontWeight.BOLD, color=ft.colors.WHITE),
                        ft.TextButton("Términos", style=ft.ButtonStyle(color=ft.colors.GREY_500)),
                        ft.TextButton("Privacidad", style=ft.ButtonStyle(color=ft.colors.GREY_500)),
                        ft.TextButton("Cookies", style=ft.ButtonStyle(color=ft.colors.GREY_500)),
                    ], spacing=5),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                
                ft.Container(height=40),
                ft.Divider(color=ft.colors.with_opacity(0.1, ft.colors.WHITE)),
                ft.Container(height=20),
                
                ft.Row([
                    ft.Text(
                        "© 2026 BioTraining Consultores. Todos los derechos reservados.",
                        size=14,
                        color=ft.colors.GREY_600,
                    ),
                    ft.Container(expand=True),
                    ft.Row([
                        ft.IconButton(ft.icons.FACEBOOK, icon_color=ft.colors.GREY_500, icon_size=20),
                        ft.IconButton(ft.icons.TWITTER, icon_color=ft.colors.GREY_500, icon_size=20),
                        ft.IconButton(ft.icons.LINKEDIN, icon_color=ft.colors.GREY_500, icon_size=20),
                        ft.IconButton(ft.icons.EMAIL, icon_color=ft.colors.GREY_500, icon_size=20),
                    ], spacing=5),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ]),
            padding=60,
        )


def main(page: ft.Page):
    """Función principal"""
    page.title = "BioTraining SaaS - Automatización de Marketing"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.spacing = 0
    page.scroll = ft.ScrollMode.AUTO
    page.bgcolor = "#0A0A0A"
    
    page.theme = ft.Theme(
        color_scheme_seed=ft.colors.CYAN,
        use_material3=True,
    )
    
    # Crear vista mejorada
    landing = ImprovedLandingView(page)
    view = landing.build()
    
    page.views.append(view)
    page.update()


if __name__ == "__main__":
    print("🚀 Iniciando BioTraining Landing Page MEJORADA...")
    print("📱 Abriendo en navegador en http://localhost:8080...")
    print("\n✨ Nuevas características:")
    print("  • Logo y branding mejorado")
    print("  • Sección de estadísticas")
    print("  • Cómo funciona (3 pasos)")
    print("  • Testimonios de clientes")
    print("  • FAQ completo")
    print("  • CTA final potente")
    print("  • Footer expandido")
    print("\n")
    
    ft.app(
        target=main,
        view=ft.AppView.WEB_BROWSER,
        port=8080
    )
