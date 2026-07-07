class IAService : 
    def __init__(self, rag_chain):
        self.rag_chain = rag_chain

    def corrigir_redacao(self, texto) : 
        resposta = self.rag_chain.run(texto)
        return resposta