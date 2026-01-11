"""
Servicio de Email (SendGrid/Resend)
"""
import logging
from typing import Optional, List
from config.settings import settings

logger = logging.getLogger(__name__)

# Intentar importar SendGrid
try:
    from sendgrid import SendGridAPIClient
    from sendgrid.helpers.mail import Mail, Email, To, Content
    SENDGRID_AVAILABLE = True
except ImportError:
    SENDGRID_AVAILABLE = False
    logger.warning("SendGrid no instalado")

# Intentar importar Resend
try:
    import resend
    RESEND_AVAILABLE = True
except ImportError:
    RESEND_AVAILABLE = False
    logger.warning("Resend no instalado")


class EmailService:
    """Servicio para envío de emails"""
    
    def __init__(self):
        self.provider = None
        
        # Configurar provider disponible
        if settings.SENDGRID_API_KEY and SENDGRID_AVAILABLE:
            self.provider = 'sendgrid'
            self.sg_client = SendGridAPIClient(settings.SENDGRID_API_KEY)
            logger.info("✓ Email service: SendGrid")
        elif settings.RESEND_API_KEY and RESEND_AVAILABLE:
            self.provider = 'resend'
            resend.api_key = settings.RESEND_API_KEY
            logger.info("✓ Email service: Resend")
        else:
            logger.warning("⚠ No email provider configured")
    
    def send_email(
        self,
        to_email: str,
        subject: str,
        html_content: str,
        from_email: str = "noreply@biotraining.com",
        from_name: str = "BioTraining"
    ) -> bool:
        """
        Enviar un email
        
        Args:
            to_email: Email del destinatario
            subject: Asunto del email
            html_content: Contenido HTML del email
            from_email: Email del remitente
            from_name: Nombre del remitente
        
        Returns:
            True si se envió exitosamente
        """
        if not self.provider:
            logger.error("No email provider configured")
            return False
        
        try:
            if self.provider == 'sendgrid':
                return self._send_with_sendgrid(
                    to_email, subject, html_content, from_email, from_name
                )
            elif self.provider == 'resend':
                return self._send_with_resend(
                    to_email, subject, html_content, from_email, from_name
                )
        except Exception as e:
            logger.error(f"Error sending email: {e}")
            return False
    
    def _send_with_sendgrid(
        self,
        to_email: str,
        subject: str,
        html_content: str,
        from_email: str,
        from_name: str
    ) -> bool:
        """Enviar con SendGrid"""
        message = Mail(
            from_email=Email(from_email, from_name),
            to_emails=To(to_email),
            subject=subject,
            html_content=Content("text/html", html_content)
        )
        
        response = self.sg_client.send(message)
        
        if response.status_code in [200, 201, 202]:
            logger.info(f"✓ Email sent to {to_email}")
            return True
        else:
            logger.error(f"✗ SendGrid error: {response.status_code}")
            return False
    
    def _send_with_resend(
        self,
        to_email: str,
        subject: str,
        html_content: str,
        from_email: str,
        from_name: str
    ) -> bool:
        """Enviar con Resend"""
        params = {
            "from": f"{from_name} <{from_email}>",
            "to": [to_email],
            "subject": subject,
            "html": html_content
        }
        
        email = resend.Emails.send(params)
        logger.info(f"✓ Email sent to {to_email} (Resend ID: {email['id']})")
        return True
    
    def send_welcome_email(self, to_email: str, user_name: str) -> bool:
        """Enviar email de bienvenida"""
        subject = "¡Bienvenido a BioTraining!"
        html_content = f"""
        <html>
            <body style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
                <h1 style="color: #00D9FF;">¡Hola {user_name}!</h1>
                <p>Bienvenido a <strong>BioTraining SaaS</strong>, tu plataforma de automatización de marketing digital.</p>
                
                <h2>¿Qué puedes hacer ahora?</h2>
                <ul>
                    <li>✅ Crear tu primera campaña de email</li>
                    <li>✅ Configurar workflows automatizados</li>
                    <li>✅ Ver métricas en tiempo real</li>
                </ul>
                
                <p>
                    <a href="https://app.biotraining.com/dashboard" 
                       style="background-color: #00D9FF; color: white; padding: 12px 24px; 
                              text-decoration: none; border-radius: 5px; display: inline-block;">
                        Ir al Dashboard
                    </a>
                </p>
                
                <p style="color: #666; font-size: 14px; margin-top: 30px;">
                    Si tienes preguntas, responde a este email o visita nuestro 
                    <a href="https://biotraining.com/soporte">centro de ayuda</a>.
                </p>
                
                <hr style="border: none; border-top: 1px solid #eee; margin: 30px 0;">
                <p style="color: #999; font-size: 12px;">
                    BioTraining Consultores © 2026<br>
                    <a href="https://biotraining.com">biotraining.com</a>
                </p>
            </body>
        </html>
        """
        
        return self.send_email(to_email, subject, html_content)
    
    def send_password_reset_email(self, to_email: str, reset_token: str) -> bool:
        """Enviar email de recuperación de contraseña"""
        reset_url = f"https://app.biotraining.com/reset-password?token={reset_token}"
        
        subject = "Recupera tu contraseña - BioTraining"
        html_content = f"""
        <html>
            <body style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
                <h1 style="color: #00D9FF;">Recuperación de Contraseña</h1>
                <p>Recibimos una solicitud para restablecer tu contraseña.</p>
                
                <p>Haz clic en el siguiente botón para crear una nueva contraseña:</p>
                
                <p>
                    <a href="{reset_url}" 
                       style="background-color: #00D9FF; color: white; padding: 12px 24px; 
                              text-decoration: none; border-radius: 5px; display: inline-block;">
                        Restablecer Contraseña
                    </a>
                </p>
                
                <p style="color: #666; font-size: 14px;">
                    Este enlace expirará en 1 hora por seguridad.
                </p>
                
                <p style="color: #999; font-size: 12px; margin-top: 30px;">
                    Si no solicitaste este cambio, ignora este email.
                </p>
            </body>
        </html>
        """
        
        return self.send_email(to_email, subject, html_content)


# Instancia global
email_service = EmailService()
