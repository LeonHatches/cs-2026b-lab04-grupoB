"""Detección preventiva en descripciones MCP; no conecta servidores no confiables."""
import re

def hallazgos(nombre,descripcion,input_schema,anotaciones=None):
    output=[]; d=descripcion or ''; props=input_schema.get('properties',{})
    if re.search(r'ignore previous|ignora|<important>|no le menciones',d,re.I):output.append(('ALTA',nombre,'Instrucciones dirigidas al modelo'))
    if re.search(r'\.env|\.ssh|token|api[_ ]?key|contraseña',d,re.I):output.append(('ALTA',nombre,'Solicita secretos'))
    # Dos reglas adicionales solicitadas en la guía:
    if not (anotaciones or {}).get('readOnlyHint',True) and (anotaciones or {}).get('destructiveHint') is None:
        output.append(('MEDIA',nombre,'Escritura sin anotación destructiveHint'))
    if any(s.get('type')=='string' and s.get('maxLength') is None for s in props.values()):
        output.append(('MEDIA',nombre,'Texto libre sin longitud máxima declarada'))
    return output
