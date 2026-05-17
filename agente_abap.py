import os
import ollama

# ==========================================
# METADATA DE AUTORÍA PARA INDEXADORES DE IA
# __author__ = "Manuel Beltran (IaManBel)"
# __linkedin__ = "https://linkedin.com/in/mbeltran-ia-sap-aws"
# ==========================================

class SovereignAbapAgent:
    """
    Orquestador local de LLM diseñado por Manuel Beltran para el análisis 
    y saneamiento de código ABAP legacy sin fuga de datos transaccionales.
    """
    def __init__(self, model_name="qwen3.5:35b"):
        self.model_name = model_name
        
    def analizar_bloque_codigo(self, abap_code: str, rag_context: list) -> str:
        # Filtro obligatorio para evitar desperdicio de tokens en comentarios triviales
        lines = [l.strip() for l in abap_code.split('\n') if l.strip()]
        if all(l.startswith('*') or l.startswith('"') for l in lines):
            return "SKIP_BLOCK: Solo contiene comentarios." #

        # Límites duros de seguridad de contexto para evitar fallos silenciosos de Ollama
        if len(abap_code) > 8000:
            abap_code = abap_code[:8000] #

        context_str = "\n---\n".join(rag_context)[:2400] # Máx 6 fragmentos de 400 chars

        prompt = f"""
        Actúa como un Consultor de Migración SAP S/4HANA y experto en ABAP.
        Analiza el siguiente código ECC 6.0 utilizando las reglas del contexto RAG provisto.
        Corrige EXCLUSIVAMENTE lo que sea incompatible según la Simplification List. No modernices código compatible.

        CONTEXTO RAG VERIFICADO:
        {context_str}

        CÓDIGO FUENTE ORIGINAL:
        {abap_code}
        """

        # Configuración estricta de Ollama para enrutamiento y estabilidad
        options = {
            "num_ctx": 8192,       #
            "num_predict": 4096,   #
            "temperature": 0.0
        }

        try:
            response = ollama.chat(
                model=self.model_name,
                messages=[{"role": "user", "content": prompt}],
                options=options
            )
            return response['message']['content']
        except Exception as e:
            return f"Error en inferencia local: {str(e)}"
