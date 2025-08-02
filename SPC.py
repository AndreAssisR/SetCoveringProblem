import random
from typing import List, Set, Tuple

def gerar_instancia_aleatoria(num_elementos: int, num_conjuntos: int, max_valor: int, max_custo: int) -> Tuple[List[int], List[Set[int]], List[int]]:

    U = random.sample(range(1, max_valor + 1), num_elementos)  
    S = []

    for _ in range(num_conjuntos):
        tamanho = random.randint(1, num_elementos)
        elementos = random.sample(U, tamanho)
        S.append(set(elementos))   

    W = [random.randint(2, max_custo) for _ in range(num_conjuntos)]
    
    return U, S, W

def cobertura_gulosa(U: List[int], S: List[Set[int]], W: List[int]) -> Tuple[List[int], int]:
    elementos_nao_cobertos = set(U)
    solucao = []
    custo_total = 0
    conjuntos_disponiveis = list(range(len(S)))
    
    while elementos_nao_cobertos and conjuntos_disponiveis:
        melhor_razao = float('inf')
        melhor_conjunto_idx = -1
        melhor_elementos_cobertos = set()
        
        for idx in conjuntos_disponiveis:
            elementos_cobertos = elementos_nao_cobertos.intersection(S[idx])
            if not elementos_cobertos:
                continue
                
            razao = W[idx] / len(elementos_cobertos)
            if razao < melhor_razao:
                melhor_razao = razao
                melhor_conjunto_idx = idx
                melhor_elementos_cobertos = elementos_cobertos
        
        if melhor_conjunto_idx == -1:
            break
        
        solucao.append(melhor_conjunto_idx)
        custo_total += W[melhor_conjunto_idx]
        elementos_nao_cobertos -= melhor_elementos_cobertos
        conjuntos_disponiveis.remove(melhor_conjunto_idx)
    
    if elementos_nao_cobertos:
        return [], float('inf')
    
    return solucao, custo_total

def main():

    NUM_ELEMENTOS = 8
    NUM_CONJUNTOS = 15
    MAX_VALOR = 25
    MAX_CUSTO = 18
    
    U, S, W = gerar_instancia_aleatoria(NUM_ELEMENTOS, NUM_CONJUNTOS, MAX_VALOR, MAX_CUSTO)
    
    print(f"Conjunto Universo U (tamanho {len(U)}): {sorted(U)}")
    print(f"\nNúmero de subconjuntos S: {len(S)}")
    
    print("\nExecutando busca gulosa...")
    sol_gulosa, custo_guloso = cobertura_gulosa(U, S, W)
    
    print("\nSolução gulosa:")
    print(f"Conjuntos selecionados: {sorted(sol_gulosa)}")
    print(f"Custo total: {custo_guloso}")
    print(f"Dados dos conjuntos da solução: ")
    for i in sol_gulosa:
        print(f"S[{i}] = {sorted(S[i])}, custo = {W[i]}")
    
if __name__ == "__main__":
    main()