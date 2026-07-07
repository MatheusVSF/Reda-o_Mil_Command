class ChainAdapter : 
        def __init__(self, target_chain):
            self.target_chain = target_chain
        
        def run(self, texto: str) :
            resposta = self.target_chain.invoke({"texto": texto})
            return resposta.content