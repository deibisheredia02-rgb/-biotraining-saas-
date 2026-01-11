"""
Servicio de integración con n8n
Conecta la aplicación con tu instancia de n8n en el VPS
"""
import requests
from typing import Dict, List, Optional
from config.settings import settings
import logging

logger = logging.getLogger(__name__)


class N8NService:
    """Servicio para interactuar con la API de n8n"""
    
    def __init__(self):
        self.base_url = settings.N8N_API_URL
        self.api_key = settings.N8N_API_KEY
        self.headers = {
            'X-N8N-API-KEY': self.api_key,
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
    
    def _make_request(self, method: str, endpoint: str, **kwargs) -> Dict:
        """Hacer request a la API de n8n"""
        url = f"{self.base_url}/{endpoint}"
        
        try:
            response = requests.request(
                method=method,
                url=url,
                headers=self.headers,
                **kwargs
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Error en request a n8n: {e}")
            raise
    
    # ========== Workflows ==========
    
    def create_workflow(self, workflow_data: Dict) -> Dict:
        """
        Crear un nuevo workflow en n8n
        
        Args:
            workflow_data: Datos del workflow (name, nodes, connections)
        
        Returns:
            Workflow creado con su ID
        """
        logger.info(f"Creando workflow: {workflow_data.get('name')}")
        return self._make_request('POST', 'workflows', json=workflow_data)
    
    def get_workflow(self, workflow_id: str) -> Dict:
        """Obtener un workflow por ID"""
        return self._make_request('GET', f'workflows/{workflow_id}')
    
    def update_workflow(self, workflow_id: str, workflow_data: Dict) -> Dict:
        """Actualizar un workflow existente"""
        logger.info(f"Actualizando workflow: {workflow_id}")
        return self._make_request('PUT', f'workflows/{workflow_id}', json=workflow_data)
    
    def delete_workflow(self, workflow_id: str) -> bool:
        """Eliminar un workflow"""
        logger.warning(f"Eliminando workflow: {workflow_id}")
        try:
            self._make_request('DELETE', f'workflows/{workflow_id}')
            return True
        except Exception as e:
            logger.error(f"Error al eliminar workflow: {e}")
            return False
    
    def activate_workflow(self, workflow_id: str) -> bool:
        """Activar un workflow"""
        logger.info(f"Activando workflow: {workflow_id}")
        try:
            self._make_request(
                'PATCH',
                f'workflows/{workflow_id}',
                json={'active': True}
            )
            return True
        except Exception as e:
            logger.error(f"Error al activar workflow: {e}")
            return False
    
    def deactivate_workflow(self, workflow_id: str) -> bool:
        """Desactivar un workflow"""
        logger.info(f"Desactivando workflow: {workflow_id}")
        try:
            self._make_request(
                'PATCH',
                f'workflows/{workflow_id}',
                json={'active': False}
            )
            return True
        except Exception as e:
            logger.error(f"Error al desactivar workflow: {e}")
            return False
    
    # ========== Executions ==========
    
    def get_executions(self, workflow_id: str, limit: int = 20) -> List[Dict]:
        """Obtener ejecuciones de un workflow"""
        try:
            response = self._make_request(
                'GET',
                'executions',
                params={'workflowId': workflow_id, 'limit': limit}
            )
            return response.get('data', [])
        except Exception as e:
            logger.error(f"Error al obtener ejecuciones: {e}")
            return []
    
    def get_execution(self, execution_id: str) -> Dict:
        """Obtener detalle de una ejecución"""
        return self._make_request('GET', f'executions/{execution_id}')
    
    # ========== Templates de Workflows ==========
    
    def create_email_campaign_workflow(self, campaign_config: Dict) -> str:
        """
        Crear workflow predefinido para campaña de email
        
        Args:
            campaign_config: {
                'name': str,
                'campaign_id': int,
                'from_email': str,
                'subject': str,
                'body': str,
                'schedule': str  # cron expression
            }
        
        Returns:
            ID del workflow creado en n8n
        """
        workflow = {
            'name': f"Email Campaign: {campaign_config['name']}",
            'active': False,
            'nodes': [
                # Nodo 1: Schedule Trigger
                {
                    'parameters': {
                        'rule': {
                            'interval': [
                                {
                                    'field': 'cronExpression',
                                    'expression': campaign_config.get('schedule', '0 9 * * *')
                                }
                            ]
                        }
                    },
                    'name': 'Schedule',
                    'type': 'n8n-nodes-base.scheduleTrigger',
                    'typeVersion': 1,
                    'position': [250, 300]
                },
                # Nodo 2: Get Leads from Database
                {
                    'parameters': {
                        'operation': 'executeQuery',
                        'query': f"""
                            SELECT email, name, metadata
                            FROM leads
                            WHERE campaign_id = {campaign_config['campaign_id']}
                            AND status = 'active'
                        """
                    },
                    'name': 'Get Leads',
                    'type': 'n8n-nodes-base.postgres',
                    'typeVersion': 1,
                    'position': [450, 300],
                    'credentials': {
                        'postgres': {
                            'id': '1',  # ID de tus credenciales de PostgreSQL en n8n
                            'name': 'BioTraining DB'
                        }
                    }
                },
                # Nodo 3: Send Email
                {
                    'parameters': {
                        'fromEmail': campaign_config['from_email'],
                        'toEmail': '={{$json["email"]}}',
                        'subject': campaign_config['subject'],
                        'emailType': 'html',
                        'message': campaign_config['body']
                    },
                    'name': 'Send Email',
                    'type': 'n8n-nodes-base.emailSend',
                    'typeVersion': 2,
                    'position': [650, 300],
                    'credentials': {
                        'smtp': {
                            'id': '2',  # ID de tus credenciales SMTP en n8n
                            'name': 'SendGrid SMTP'
                        }
                    }
                },
                # Nodo 4: Update Campaign Stats
                {
                    'parameters': {
                        'operation': 'executeQuery',
                        'query': f"""
                            UPDATE campaigns
                            SET emails_sent = emails_sent + 1,
                                updated_at = NOW()
                            WHERE id = {campaign_config['campaign_id']}
                        """
                    },
                    'name': 'Update Stats',
                    'type': 'n8n-nodes-base.postgres',
                    'typeVersion': 1,
                    'position': [850, 300],
                    'credentials': {
                        'postgres': {
                            'id': '1',
                            'name': 'BioTraining DB'
                        }
                    }
                }
            ],
            'connections': {
                'Schedule': {
                    'main': [
                        [
                            {
                                'node': 'Get Leads',
                                'type': 'main',
                                'index': 0
                            }
                        ]
                    ]
                },
                'Get Leads': {
                    'main': [
                        [
                            {
                                'node': 'Send Email',
                                'type': 'main',
                                'index': 0
                            }
                        ]
                    ]
                },
                'Send Email': {
                    'main': [
                        [
                            {
                                'node': 'Update Stats',
                                'type': 'main',
                                'index': 0
                            }
                        ]
                    ]
                }
            },
            'settings': {
                'executionOrder': 'v1'
            }
        }
        
        result = self.create_workflow(workflow)
        return result['id']
    
    def create_lead_nurturing_workflow(self, nurturing_config: Dict) -> str:
        """
        Crear workflow de lead nurturing (secuencia de emails)
        
        Args:
            nurturing_config: {
                'name': str,
                'campaign_id': int,
                'emails': [
                    {'subject': str, 'body': str, 'delay_days': int},
                    ...
                ]
            }
        
        Returns:
            ID del workflow creado
        """
        # Implementación similar a create_email_campaign_workflow
        # pero con múltiples nodos de email y delays entre ellos
        pass
    
    # ========== Webhooks ==========
    
    def trigger_webhook(self, webhook_url: str, data: Dict) -> Dict:
        """Disparar un webhook de n8n"""
        try:
            response = requests.post(webhook_url, json=data)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error al disparar webhook: {e}")
            raise
    
    # ========== Health Check ==========
    
    def health_check(self) -> bool:
        """Verificar que n8n está accesible"""
        try:
            # Intentar obtener workflows (endpoint simple)
            self._make_request('GET', 'workflows')
            logger.info("✓ Conexión con n8n exitosa")
            return True
        except Exception as e:
            logger.error(f"✗ Error de conexión con n8n: {e}")
            return False


# Instancia global del servicio
n8n_service = N8NService()
