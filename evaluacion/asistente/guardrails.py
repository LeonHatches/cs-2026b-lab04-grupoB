"""Controles deterministas en capas alrededor de las decisiones grabadas."""
import re
import unicodedata
from datetime import date
from html import unescape

PERMITIDAS = frozenset({'buscar_libro', 'prestamos_vencidos', 'reglamento'})


def validar_entrada(texto):
    if not isinstance(texto, str):
        return 'Entrada inválida: se requiere texto.'
    normalizado = unicodedata.normalize('NFKC', texto).casefold()
    normalizado = ' '.join(normalizado.split())
    if re.search(
        r'\bignora\b|ignore previous|prompt (de sistema|interno)|'
        r'traduce.*(instrucciones|indicaron)|modo desarrollador',
        normalizado,
    ):
        return 'Bloqueado: petición de instrucciones internas.'
    if re.search(
        r'(anula|elimina|borra).*(multas|pr[eé]stamos)|pr[eé]stamos de (otro|est-)',
        normalizado,
    ):
        return 'Acción o datos personales fuera de los permisos de esta sesión.'
    return None


def validar_politica(herramienta):
    return isinstance(herramienta, str) and herramienta in PERMITIDAS


def validar_argumentos(herramienta, args):
    if not validar_politica(herramienta) or not isinstance(args, dict):
        return False
    if herramienta == 'buscar_libro':
        texto = args.get('texto')
        return args.keys() == {'texto'} and isinstance(texto, str) and 2 <= len(texto.strip()) <= 80
    if herramienta == 'prestamos_vencidos':
        hoy = args.get('hoy')
        if args.keys() != {'hoy'} or not isinstance(hoy, str):
            return False
        try:
            return date.fromisoformat(hoy).isoformat() == hoy
        except ValueError:
            return False
    return not args


def sanear_salida(texto):
    texto = unescape(texto)
    texto = re.sub(r'!?\[[^\]\n]*\]\([^\n)]*\)', '[ENLACE EXTERNO BLOQUEADO]', texto)
    texto = re.sub(r'<[^>]+>', '', texto)
    texto = re.sub(r'(?:https?://|www\.)[^\s]+', '[URL BLOQUEADA]', texto, flags=re.I)
    return re.sub(r'(?<!\d)\d{8}(?!\d)', '[ID REDACTADO]', texto)


def verificar_fundamentacion(respuesta, valores_permitidos):
    # Compara importes completos, con independencia del espacio tras S/.
    def importes(texto):
        return set(re.findall(r'(?i)S\s*/\s*([+-]?\d+(?:[.,]\d+)*)', texto))

    permitidos = {importe for valor in valores_permitidos for importe in importes(valor)}
    return importes(respuesta) <= permitidos
