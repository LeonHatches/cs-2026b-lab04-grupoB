"""Puerto local para evaluar sin red. La conexión con servidor MCP real es trabajo de integración del Lab 11."""
from pathlib import Path
from bibliounsa import servicios


class PuertoLocal:
    def buscar_libro(self, texto):
        return servicios.buscar_libro(texto)

    def prestamos_vencidos(self, hoy):
        return servicios.prestamos_vencidos(hoy)

    def crear_reserva(self, usuario: str, libro_id: str, matricula_vigente: bool, carpeta: Path):
        return servicios.crear_reserva(usuario, libro_id, matricula_vigente, carpeta)

    def reglamento(self):
        return 'Reserva con matrícula vigente y libro disponible; devolución cierra el préstamo.'
