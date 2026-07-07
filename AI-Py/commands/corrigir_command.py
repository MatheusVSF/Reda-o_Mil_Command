from commands.command import Command

class CorrigirRedacaoCommand (Command) :
    def __init__(self, ai_service, texto):
        self.ai_service = ai_service
        self.texto = texto

    def execute(self):
        return self.ai_service.corrigir_redacao(self.texto)