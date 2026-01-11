"""
Vistas de Autenticación - Login y Registro
Parte de la Fase 1 del proyecto BioTraining SaaS
"""
import flet as ft


class LoginView:
    """Vista de inicio de sesión"""
    
    def __init__(self, page: ft.Page):
        self.page = page
        self.email_field = ft.TextField(
            label="Email",
            hint_text="tu@email.com",
            prefix_icon=ft.icons.EMAIL,
            border_color=ft.colors.GREY_700,
            focused_border_color=ft.colors.CYAN_400,
            text_style=ft.TextStyle(color=ft.colors.WHITE),
            label_style=ft.TextStyle(color=ft.colors.GREY_500),
        )
        self.password_field = ft.TextField(
            label="Contraseña",
            hint_text="••••••••",
            prefix_icon=ft.icons.LOCK,
            password=True,
            can_reveal_password=True,
            border_color=ft.colors.GREY_700,
            focused_border_color=ft.colors.CYAN_400,
            text_style=ft.TextStyle(color=ft.colors.WHITE),
            label_style=ft.TextStyle(color=ft.colors.GREY_500),
        )
    
    def build(self) -> ft.View:
        """Construir vista de login"""
        return ft.View(
            "/login",
            controls=[
                ft.Container(
                    content=ft.Row([
                        # Left side - Image/Branding
                        ft.Container(
                            content=ft.Column([
                                ft.Image(
                                    src="static/images/logo.png",
                                    width=120,
                                    height=120,
                                    fit=ft.ImageFit.CONTAIN,
                                ),
                                ft.Container(height=30),
                                ft.Text(
                                    "Automatiza tu Marketing",
                                    size=36,
                                    weight=ft.FontWeight.BOLD,
                                    color=ft.colors.WHITE,
                                    text_align=ft.TextAlign.CENTER,
                                ),
                                ft.Text(
                                    "sin Código",
                                    size=36,
                                    weight=ft.FontWeight.BOLD,
                                    color=ft.colors.CYAN_400,
                                    text_align=ft.TextAlign.CENTER,
                                ),
                                ft.Container(height=20),
                                ft.Text(
                                    "Plataforma SaaS completa para automatización\nde marketing digital con IA",
                                    size=16,
                                    color=ft.colors.GREY_400,
                                    text_align=ft.TextAlign.CENTER,
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            alignment=ft.MainAxisAlignment.CENTER),
                            expand=True,
                            bgcolor=ft.colors.with_opacity(0.03, ft.colors.WHITE),
                            padding=60,
                        ),
                        
                        # Right side - Login Form
                        ft.Container(
                            content=ft.Column([
                                # Back button
                                ft.Row([
                                    ft.IconButton(
                                        ft.icons.ARROW_BACK,
                                        icon_color=ft.colors.GREY_500,
                                        on_click=lambda _: self.page.go("/"),
                                    ),
                                ]),
                                
                                ft.Container(expand=True),
                                
                                # Form
                                ft.Column([
                                    ft.Text(
                                        "Iniciar Sesión",
                                        size=32,
                                        weight=ft.FontWeight.BOLD,
                                        color=ft.colors.WHITE,
                                    ),
                                    ft.Text(
                                        "Accede a tu cuenta de BioTraining",
                                        size=14,
                                        color=ft.colors.GREY_500,
                                    ),
                                    
                                    ft.Container(height=40),
                                    
                                    self.email_field,
                                    ft.Container(height=20),
                                    self.password_field,
                                    
                                    ft.Container(height=10),
                                    
                                    ft.Row([
                                        ft.Checkbox(
                                            label="Recordarme",
                                            fill_color=ft.colors.CYAN_600,
                                            check_color=ft.colors.WHITE,
                                        ),
                                        ft.Container(expand=True),
                                        ft.TextButton(
                                            "¿Olvidaste tu contraseña?",
                                            style=ft.ButtonStyle(color=ft.colors.CYAN_400),
                                        ),
                                    ]),
                                    
                                    ft.Container(height=30),
                                    
                                    ft.ElevatedButton(
                                        "Iniciar Sesión",
                                        width=400,
                                        height=50,
                                        on_click=self._handle_login,
                                        style=ft.ButtonStyle(
                                            bgcolor=ft.colors.CYAN_600,
                                            color=ft.colors.WHITE,
                                        ),
                                    ),
                                    
                                    ft.Container(height=20),
                                    
                                    ft.Row([
                                        ft.Text(
                                            "¿No tienes cuenta?",
                                            size=14,
                                            color=ft.colors.GREY_500,
                                        ),
                                        ft.TextButton(
                                            "Regístrate gratis",
                                            on_click=lambda _: self.page.go("/register"),
                                            style=ft.ButtonStyle(color=ft.colors.CYAN_400),
                                        ),
                                    ], alignment=ft.MainAxisAlignment.CENTER),
                                    
                                    ft.Container(height=30),
                                    
                                    # Divider
                                    ft.Row([
                                        ft.Container(
                                            height=1,
                                            bgcolor=ft.colors.GREY_800,
                                            expand=True,
                                        ),
                                        ft.Text(
                                            "  o continúa con  ",
                                            size=12,
                                            color=ft.colors.GREY_600,
                                        ),
                                        ft.Container(
                                            height=1,
                                            bgcolor=ft.colors.GREY_800,
                                            expand=True,
                                        ),
                                    ]),
                                    
                                    ft.Container(height=20),
                                    
                                    # Social Login
                                    ft.Row([
                                        ft.OutlinedButton(
                                            content=ft.Row([
                                                ft.Icon(ft.icons.G_MOBILEDATA, size=24),
                                                ft.Text("Google"),
                                            ], spacing=10, alignment=ft.MainAxisAlignment.CENTER),
                                            width=190,
                                            height=45,
                                            style=ft.ButtonStyle(
                                                side=ft.BorderSide(1, ft.colors.GREY_700),
                                                color=ft.colors.WHITE,
                                            ),
                                        ),
                                        ft.OutlinedButton(
                                            content=ft.Row([
                                                ft.Icon(ft.icons.FACEBOOK, size=24),
                                                ft.Text("Facebook"),
                                            ], spacing=10, alignment=ft.MainAxisAlignment.CENTER),
                                            width=190,
                                            height=45,
                                            style=ft.ButtonStyle(
                                                side=ft.BorderSide(1, ft.colors.GREY_700),
                                                color=ft.colors.WHITE,
                                            ),
                                        ),
                                    ], spacing=20, alignment=ft.MainAxisAlignment.CENTER),
                                ], width=400),
                                
                                ft.Container(expand=True),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            alignment=ft.MainAxisAlignment.CENTER),
                            width=600,
                            padding=60,
                        ),
                    ], spacing=0, expand=True),
                    expand=True,
                )
            ],
            bgcolor="#0A0A0A",
            padding=0,
        )
    
    def _handle_login(self, e):
        """Manejar inicio de sesión"""
        # Validación simple (en producción, verificar con base de datos)
        if self.email_field.value and self.password_field.value:
            # Simular login exitoso
            self.page.go("/dashboard")
        else:
            # Mostrar error
            self.page.show_snack_bar(
                ft.SnackBar(
                    content=ft.Text("Por favor completa todos los campos"),
                    bgcolor=ft.colors.RED_400,
                )
            )


class RegisterView:
    """Vista de registro"""
    
    def __init__(self, page: ft.Page):
        self.page = page
        self.company_field = ft.TextField(
            label="Nombre de la Empresa",
            hint_text="Mi Empresa S.A.",
            prefix_icon=ft.icons.BUSINESS,
            border_color=ft.colors.GREY_700,
            focused_border_color=ft.colors.CYAN_400,
            text_style=ft.TextStyle(color=ft.colors.WHITE),
            label_style=ft.TextStyle(color=ft.colors.GREY_500),
        )
        self.name_field = ft.TextField(
            label="Nombre Completo",
            hint_text="Juan Pérez",
            prefix_icon=ft.icons.PERSON,
            border_color=ft.colors.GREY_700,
            focused_border_color=ft.colors.CYAN_400,
            text_style=ft.TextStyle(color=ft.colors.WHITE),
            label_style=ft.TextStyle(color=ft.colors.GREY_500),
        )
        self.email_field = ft.TextField(
            label="Email",
            hint_text="tu@email.com",
            prefix_icon=ft.icons.EMAIL,
            border_color=ft.colors.GREY_700,
            focused_border_color=ft.colors.CYAN_400,
            text_style=ft.TextStyle(color=ft.colors.WHITE),
            label_style=ft.TextStyle(color=ft.colors.GREY_500),
        )
        self.password_field = ft.TextField(
            label="Contraseña",
            hint_text="Mínimo 8 caracteres",
            prefix_icon=ft.icons.LOCK,
            password=True,
            can_reveal_password=True,
            border_color=ft.colors.GREY_700,
            focused_border_color=ft.colors.CYAN_400,
            text_style=ft.TextStyle(color=ft.colors.WHITE),
            label_style=ft.TextStyle(color=ft.colors.GREY_500),
        )
    
    def build(self) -> ft.View:
        """Construir vista de registro"""
        return ft.View(
            "/register",
            controls=[
                ft.Container(
                    content=ft.Row([
                        # Left side - Form
                        ft.Container(
                            content=ft.Column([
                                # Back button
                                ft.Row([
                                    ft.IconButton(
                                        ft.icons.ARROW_BACK,
                                        icon_color=ft.colors.GREY_500,
                                        on_click=lambda _: self.page.go("/"),
                                    ),
                                ]),
                                
                                ft.Container(expand=True),
                                
                                # Form
                                ft.Column([
                                    ft.Text(
                                        "Crear Cuenta",
                                        size=32,
                                        weight=ft.FontWeight.BOLD,
                                        color=ft.colors.WHITE,
                                    ),
                                    ft.Text(
                                        "Empieza gratis - 14 días de prueba",
                                        size=14,
                                        color=ft.colors.GREY_500,
                                    ),
                                    
                                    ft.Container(height=40),
                                    
                                    self.company_field,
                                    ft.Container(height=15),
                                    self.name_field,
                                    ft.Container(height=15),
                                    self.email_field,
                                    ft.Container(height=15),
                                    self.password_field,
                                    
                                    ft.Container(height=20),
                                    
                                    ft.Checkbox(
                                        label="Acepto los términos y condiciones",
                                        fill_color=ft.colors.CYAN_600,
                                        check_color=ft.colors.WHITE,
                                    ),
                                    
                                    ft.Container(height=30),
                                    
                                    ft.ElevatedButton(
                                        "Crear Cuenta Gratis",
                                        width=400,
                                        height=50,
                                        on_click=self._handle_register,
                                        style=ft.ButtonStyle(
                                            bgcolor=ft.colors.CYAN_600,
                                            color=ft.colors.WHITE,
                                        ),
                                    ),
                                    
                                    ft.Container(height=10),
                                    
                                    ft.Text(
                                        "✓ Sin tarjeta de crédito  •  ✓ Cancela cuando quieras",
                                        size=12,
                                        color=ft.colors.GREY_600,
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                    
                                    ft.Container(height=20),
                                    
                                    ft.Row([
                                        ft.Text(
                                            "¿Ya tienes cuenta?",
                                            size=14,
                                            color=ft.colors.GREY_500,
                                        ),
                                        ft.TextButton(
                                            "Inicia sesión",
                                            on_click=lambda _: self.page.go("/login"),
                                            style=ft.ButtonStyle(color=ft.colors.CYAN_400),
                                        ),
                                    ], alignment=ft.MainAxisAlignment.CENTER),
                                ], width=400),
                                
                                ft.Container(expand=True),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            alignment=ft.MainAxisAlignment.CENTER),
                            width=600,
                            padding=60,
                        ),
                        
                        # Right side - Benefits
                        ft.Container(
                            content=ft.Column([
                                ft.Image(
                                    src="static/images/logo.png",
                                    width=100,
                                    height=100,
                                    fit=ft.ImageFit.CONTAIN,
                                ),
                                ft.Container(height=40),
                                ft.Text(
                                    "¿Por qué BioTraining?",
                                    size=28,
                                    weight=ft.FontWeight.BOLD,
                                    color=ft.colors.WHITE,
                                ),
                                ft.Container(height=30),
                                
                                # Benefits
                                self._benefit_item(
                                    ft.icons.CHECK_CIRCLE,
                                    "14 días gratis",
                                    "Prueba todas las funciones sin compromiso"
                                ),
                                self._benefit_item(
                                    ft.icons.CHECK_CIRCLE,
                                    "Sin tarjeta de crédito",
                                    "No necesitas ingresar datos de pago"
                                ),
                                self._benefit_item(
                                    ft.icons.CHECK_CIRCLE,
                                    "Soporte en español",
                                    "Equipo disponible para ayudarte 24/7"
                                ),
                                self._benefit_item(
                                    ft.icons.CHECK_CIRCLE,
                                    "Integración con n8n",
                                    "Conecta con tu VPS y automatiza todo"
                                ),
                                self._benefit_item(
                                    ft.icons.CHECK_CIRCLE,
                                    "70% más económico",
                                    "Que HubSpot y otras plataformas"
                                ),
                                
                                ft.Container(height=40),
                                
                                ft.Container(
                                    content=ft.Column([
                                        ft.Row([
                                            ft.Icon(ft.icons.STAR, size=20, color=ft.colors.YELLOW_600),
                                            ft.Icon(ft.icons.STAR, size=20, color=ft.colors.YELLOW_600),
                                            ft.Icon(ft.icons.STAR, size=20, color=ft.colors.YELLOW_600),
                                            ft.Icon(ft.icons.STAR, size=20, color=ft.colors.YELLOW_600),
                                            ft.Icon(ft.icons.STAR, size=20, color=ft.colors.YELLOW_600),
                                        ], alignment=ft.MainAxisAlignment.CENTER),
                                        ft.Text(
                                            "4.9/5 - Más de 100 empresas confían en nosotros",
                                            size=14,
                                            color=ft.colors.GREY_400,
                                            text_align=ft.TextAlign.CENTER,
                                        ),
                                    ], spacing=10),
                                    bgcolor=ft.colors.with_opacity(0.05, ft.colors.WHITE),
                                    border_radius=12,
                                    padding=20,
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            alignment=ft.MainAxisAlignment.CENTER),
                            expand=True,
                            bgcolor=ft.colors.with_opacity(0.03, ft.colors.WHITE),
                            padding=60,
                        ),
                    ], spacing=0, expand=True),
                    expand=True,
                )
            ],
            bgcolor="#0A0A0A",
            padding=0,
        )
    
    def _benefit_item(self, icon, title, description):
        """Item de beneficio"""
        return ft.Container(
            content=ft.Row([
                ft.Icon(icon, size=24, color=ft.colors.CYAN_400),
                ft.Column([
                    ft.Text(
                        title,
                        size=16,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.WHITE,
                    ),
                    ft.Text(
                        description,
                        size=14,
                        color=ft.colors.GREY_500,
                    ),
                ], spacing=3),
            ], spacing=15),
            padding=ft.padding.symmetric(vertical=10),
        )
    
    def _handle_register(self, e):
        """Manejar registro"""
        # Validación simple
        if (self.company_field.value and self.name_field.value and 
            self.email_field.value and self.password_field.value):
            # Simular registro exitoso
            self.page.go("/dashboard")
        else:
            # Mostrar error
            self.page.show_snack_bar(
                ft.SnackBar(
                    content=ft.Text("Por favor completa todos los campos"),
                    bgcolor=ft.colors.RED_400,
                )
            )
