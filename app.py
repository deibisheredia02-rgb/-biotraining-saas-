"""
BioTraining SaaS - Aplicación Principal
Plataforma de automatización de marketing digital
"""
import flet as ft
import logging
from config import init_database, settings
from services import n8n_service, email_service

# Configurar logging
logging.basicConfig(
    level=logging.INFO if settings.DEBUG else logging.WARNING,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main(page: ft.Page):
    """Función principal de la aplicación Flet"""
    
    # Configuración de la página
    page.title = settings.APP_NAME
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.spacing = 0
    page.scroll = ft.ScrollMode.AUTO
    
    # Tema personalizado (glassmorphism style)
    page.theme = ft.Theme(
        color_scheme_seed=ft.colors.CYAN,
        use_material3=True,
    )
    
    page.fonts = {
        "Montserrat": "https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700;800;900&display=swap"
    }
    
    # Función para cambiar de vista
    def route_change(e):
        page.views.clear()
        
        # Landing Page (ruta raíz)
        if page.route == "/":
            from views.landing import LandingView
            page.views.append(LandingView(page).build())
        
        # Autenticación
        elif page.route == "/login":
            from views.auth import LoginView
            page.views.append(LoginView(page).build())
        
        elif page.route == "/register":
            from views.auth import RegisterView
            page.views.append(RegisterView(page).build())
        
        # Dashboard (requiere autenticación)
        elif page.route == "/dashboard":
            from views.dashboard import DashboardView
            page.views.append(DashboardView(page).build())
        
        # Campañas
        elif page.route == "/campaigns":
            from views.campaigns import CampaignsListView
            page.views.append(CampaignsListView(page).build())
        
        elif page.route.startswith("/campaigns/"):
            campaign_id = page.route.split("/")[-1]
            if campaign_id == "new":
                from views.campaigns import CampaignCreateView
                page.views.append(CampaignCreateView(page).build())
            else:
                from views.campaigns import CampaignDetailView
                page.views.append(CampaignDetailView(page, campaign_id).build())
        
        # 404
        else:
            page.views.append(
                ft.View(
                    "/404",
                    [
                        ft.Container(
                            content=ft.Column([
                                ft.Text("404", size=100, weight=ft.FontWeight.BOLD),
                                ft.Text("Página no encontrada", size=24),
                                ft.ElevatedButton(
                                    "Volver al inicio",
                                    on_click=lambda _: page.go("/")
                                )
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            alignment=ft.MainAxisAlignment.CENTER),
                            expand=True,
                            alignment=ft.alignment.center
                        )
                    ]
                )
            )
        
        page.update()
    
    def view_pop(e):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)
    
    page.on_route_change = route_change
    page.on_view_pop = view_pop
    
    # Ir a la ruta inicial
    page.go(page.route)


if __name__ == "__main__":
    logger.info(f"🚀 Iniciando {settings.APP_NAME} v{settings.APP_VERSION}")
    logger.info(f"🌐 Modo: {'DEBUG' if settings.DEBUG else 'PRODUCTION'}")
    
    # Inicializar base de datos
    try:
        init_database()
    except Exception as e:
        logger.error(f"Error al inicializar base de datos: {e}")
        logger.error("Asegúrate de que PostgreSQL esté corriendo y las credenciales sean correctas")
        exit(1)
    
    # Health check de n8n
    if not n8n_service.health_check():
        logger.warning("⚠ n8n no está accesible. Verifica la configuración N8N_API_URL y N8N_API_KEY")
    
    # Ejecutar aplicación
    logger.info(f"✓ Servidor corriendo en http://{settings.HOST}:{settings.PORT}")
    
    ft.app(
        target=main,
        view=ft.AppView.WEB_BROWSER,
        host=settings.HOST,
        port=settings.PORT
    )
